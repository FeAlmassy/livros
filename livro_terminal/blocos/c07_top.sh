sysctl -n hw.ncpu hw.memsize
uptime
ps -A -o pid,%cpu,%mem,comm -r | head -5
top -l 1 -n 0 | head -9
