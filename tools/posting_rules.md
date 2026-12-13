# Weekly-run posting tasks (13 Dec 2026) — rules every reminder follows
RELEASE BASE: https://github.com/thinnaitalksofficial-coder/thinnai-talks-media/releases/download/
YOUTUBE UPLOAD (Windsor youtube, account 145952, action upload_video; free plan = 1 upload/day, resets 1:30 PM IST):
 1. get_action_history connector youtube: if an upload_video with this video_url already succeeded, STOP (the daily run did it). Also skip if the day's slot already has a different video uploaded.
 2. Check the Stock row (board EwNSFacpkCutymQDD5uMQZ node 3a238caa-4dc1, sheet Stock): Ready and checked? = Yes, and Sriram's OK in dashboard decisions (ArtifactData list url https://claude.ai/artifact/31BhPpRs3NF3SaK3htcpMX collection data/team/decisions, "OK to post: …" with decision Approve). If either is missing: do not upload; PushNotification Sriram.
 3. upload_video: privacy_status private, publish_at <day>T17:00:00+05:30, made_for_kids false, title ≤ 100 chars ending "#shorts" (Tamil hook + series name), Tamil description in the style of earlier uploads with a comment question, "Illustrations, animation and voices made with AI tools; story and script by Thinnai Talks.", "Instagram: @thinnaitalksofficial" and 3 hashtags; tags 5–7. Take the story from jobs/<batch>/script.md and the Stock row.
 4. Write the result into the Stock row note (YouTube id, publish time). PushNotification only on failure.
INSTAGRAM + FACEBOOK (7:31 PM IST task):
 1. get_action_history connector instagram and facebook_organic: skip any action already done with this video_url (the daily run's 7:30/7:35 tasks may have posted it).
 2. Only post if the video's YouTube upload exists (scheduled for today) or Stock says Scheduled/Posted for today.
 3. instagram (account 17841469815837941): create_video_post with video_url, share_to_feed true, is_ai_generated true, cover_url if the release has cover.jpg, Tamil caption (hook line, one story line, comment question, "<series> | YouTube: Thinnai Talks (link in bio)", 4–5 hashtags); then create_story with the same video_url.
 4. Wait until 7:35 PM IST, then facebook_organic (account 1502741896253266) create_reel with the same video_url and caption ending "AI-assisted illustration & voice | Thinnai Talks" (read list_actions schema first).
 5. Stock row note: add "IG Reel <id> + Story, FB Reel <date>", stage Posted. PushNotification only on failure.
Never post the same video twice on a platform. Never type passwords/OTPs. Never pay or accept terms.
