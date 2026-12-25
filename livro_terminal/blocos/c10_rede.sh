ping -c 2 -q 1.1.1.1
curl -sI https://www.rust-lang.org | head -5
curl -s https://api.github.com/repos/torvalds/linux | grep -E '"(full_name|created_at|language)"'
curl -s -o /dev/null -w "%{http_code} em %{time_total}s\n" https://www.kernel.org
