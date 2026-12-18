# Careers Page Watcher

My personal little tool for job hunting. Once a day it checks a few public
careers pages for new job postings and sends me a push notification when
something new appears. The sandschina.com careers page is just one of the public
sites it reads.

It only fetches public careers pages and never logs in to any website. The token
in `watch.yaml` is my own account token for Pingbell, the push notification
service I use on my phone. It has nothing to do with any of the companies being
watched.

    python watch.py
