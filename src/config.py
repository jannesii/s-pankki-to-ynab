from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
import os
from typing import Optional
import logging
import json

logger = logging.getLogger(__name__)

@dataclass(frozen=True)
class Config:
    current_date_str: str
    csv_path: str
    csv_modded_path: str
    export_to_history_file_path: str
    export_file_path: str
    downloads_dir: str
    watch_filename: str = "export.csv"
    poll_interval_sec: float = 1.0

    @staticmethod
    def build(
        base_dir: Optional[str] = None,
        downloads_dir: Optional[str] = None,
        now: Optional[datetime] = None
    ) -> "Config":
        dt = now or datetime.now()
        current_date_str = dt.strftime('%Y-%m-%d_%H-%M-%S')

        base_dir = base_dir or os.getcwd()
        logger.debug(f"Using base_dir={base_dir}")
        
        downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
        downloads_dir = downloads_path if os.path.exists(downloads_path) else ""
                
        if not downloads_dir:
            logger.error("Downloads directory not configured. Set downloads_dir in LOCALAPPDATA/S-Pankki_to_YNAB/config.json")
            raise FileNotFoundError("Downloads directory not found. Set downloads_dir in AppData/Local/S-Pankki_to_YNAB/config.json")
        if not os.path.exists(downloads_dir):
            logger.error(f"Configured downloads_dir does not exist: {downloads_dir}")
            raise FileNotFoundError(f"Configured downloads_dir does not exist: {downloads_dir}")
        logger.info(f"Watching downloads_dir={downloads_dir}")
 
        result_dir_name = 'RESULTS'
        history_dir_name = 'History'

        export_file_path = os.path.join(base_dir, 'export.csv')
        export_to_history_file_path = os.path.join(
            base_dir, history_dir_name, f'export_{current_date_str}.csv'
        )
        csv_modded_path = os.path.join(
            base_dir, result_dir_name, f'S-Bank_YNAB_{current_date_str}.csv'
        )
        logger.debug(
            f"Paths set: export_file={export_file_path}, history_file={export_to_history_file_path}, results_file={csv_modded_path}"
        )

        return Config(
            current_date_str=current_date_str,
            csv_path=export_file_path,
            csv_modded_path=csv_modded_path,
            export_to_history_file_path=export_to_history_file_path,
            export_file_path=export_file_path,
            downloads_dir=downloads_dir,
        )
