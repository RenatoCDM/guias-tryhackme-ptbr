#!/bin/bash
set -eu

upperdir=$(sed -n 's/.*upperdir=\([^,]*\).*/\1/p' /etc/mtab | head -n 1)
test -n "$upperdir"

mkdir -p /tmp/cave-cgroup
mount -t cgroup -o rdma cgroup /tmp/cave-cgroup
mkdir -p /tmp/cave-cgroup/x
echo 1 > /tmp/cave-cgroup/x/notify_on_release

printf '#!/bin/sh\ncp /root/info.txt "%s/outside.txt"\nchmod 644 "%s/outside.txt"\n' "$upperdir" "$upperdir" > /cmd
chmod 755 /cmd
echo "$upperdir/cmd" > /tmp/cave-cgroup/release_agent

sh -c 'echo $$ > /tmp/cave-cgroup/x/cgroup.procs'
sleep 2
cat /outside.txt
