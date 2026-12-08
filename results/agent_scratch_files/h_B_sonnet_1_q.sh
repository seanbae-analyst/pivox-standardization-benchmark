#!/bin/bash
cd /home/claude/exp/hard
python3 qh.py h_B_sonnet_1 "$(cat runs/h_B_sonnet_1_pre.sql) $(cat runs/h_B_sonnet_1_pre2.sql) $1"
