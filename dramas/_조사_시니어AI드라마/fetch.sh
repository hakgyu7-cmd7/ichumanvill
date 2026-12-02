#!/bin/bash
cd "$(dirname "$0")"
: > meta.tsv
while read id; do
  yt-dlp --skip-download --no-warnings --print "%(id)s	%(upload_date)s	%(duration)s	%(channel_follower_count)s	%(view_count)s	%(like_count)s	%(comment_count)s	%(channel)s	%(title)s" "https://www.youtube.com/watch?v=$id" >> meta.tsv 2>>meta.err || echo "$id	FAIL" >> meta.tsv
  sleep 20
done < ids.txt
echo DONE >> meta.err
