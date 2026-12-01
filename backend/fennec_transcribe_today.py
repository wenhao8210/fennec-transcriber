#!/usr/bin/env python3
"""旧命令入口，转发到 wennec_transcribe_today。"""
import sys

from wennec_transcribe_today import main


if __name__ == "__main__":
    sys.exit(main())
