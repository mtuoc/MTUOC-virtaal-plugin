#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 Antoni Oliver
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.

import json
import logging
import threading
import urllib.request
from gi.repository import GLib

from .basetmmodel import BaseTMModel


class TMModel(BaseTMModel):
    """Connector de traducció automàtica per al protocol natiu MTUOC."""

    __gtype_name__ = 'MTUOCTMModel'
    display_name = _('MTUOC')
    description = _('Traducció automàtica neuronal mitjançant servidor MTUOC')
    shortname = _('MTUOC')

    default_config = {
        "host": "localhost",
        "port": "8000",
        "max_matches": "3",
    }

    def __init__(self, internal_name, controller):
        self.internal_name = internal_name
        super().__init__(controller)
        self.load_config()
        self._req_id = 0
        self._lock = threading.Lock()
        self._in_flight = set()

    def _get_server_url(self):
        host = str(self.config.get("host", "localhost")).strip()
        port = str(self.config.get("port", "8000")).strip()
        if not host.startswith(("http://", "https://")):
            host = f"http://{host}"
        host = host.rstrip("/")
        return f"{host}:{port}/translate"

    def query(self, tmcontroller, unit):
        query_str = str(unit.source)
        if not query_str or not query_str.strip():
            return

        if query_str in self.cache:
            self.emit('match-found', query_str, self.cache[query_str])
            return

        with self._lock:
            if query_str in self._in_flight:
                return
            self._in_flight.add(query_str)

        thread = threading.Thread(
            target=self._do_query,
            args=(query_str,),
            daemon=True,
        )
        thread.start()

    def _do_query(self, query_str):
        try:
            with self._lock:
                self._req_id += 1
                current_id = self._req_id

            server_url = self._get_server_url()
            payload = {
                "id": current_id,
                "src": query_str,
            }
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                server_url,
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST",
            )

            with urllib.request.urlopen(req, timeout=10) as response:
                resp_body = response.read().decode("utf-8")
                result = json.loads(resp_body)

            matches = []
            seen_targets = set()
            sys_name = result.get("system_name") or self.shortname
            main_tgt = result.get("tgt", "").strip()

            if main_tgt:
                seen_targets.add(main_tgt)
                matches.append({
                    "source": query_str,
                    "target": main_tgt,
                    "tmsource": sys_name,
                })

            alternates = result.get("alternate_translations") or []
            for alt in alternates:
                alt_tgt = ""
                if isinstance(alt, dict):
                    alt_tgt = alt.get("tgt", "").strip()
                elif isinstance(alt, str):
                    alt_tgt = alt.strip()

                if alt_tgt and alt_tgt not in seen_targets:
                    seen_targets.add(alt_tgt)
                    matches.append({
                        "source": query_str,
                        "target": alt_tgt,
                        "tmsource": f"{sys_name} (alt)",
                    })

            try:
                limit = int(self.config.get("max_matches", 3))
            except (ValueError, TypeError):
                limit = 3

            if limit > 0:
                matches = matches[:limit]

            if matches:
                self.cache[query_str] = matches
                GLib.idle_add(self.emit, 'match-found', query_str, matches)

        except Exception as e:
            logging.debug("Error connectant amb el servidor MTUOC: %s", e)
        finally:
            with self._lock:
                self._in_flight.discard(query_str)
