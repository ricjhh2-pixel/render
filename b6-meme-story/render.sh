#!/data/user/0/com.oc.ide/files/usr/bin/bash
set -euo pipefail
export PATH="/data/user/0/com.oc.ide/files/usr/bin:$PATH"
OUT="b6-meme-story/b6-meme-bug.mp4"
FONT="/system/fonts/Roboto-Bold.ttf"
[ -f "$FONT" ] || FONT="/system/fonts/DroidSans-Bold.ttf"
[ -f "$FONT" ] || FONT="/data/user/0/com.oc.ide/files/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# 9:16 1080x1920, 15s, 30fps
# Scenes as colored segments with dynamic text/shape via ffmpeg draw filters
ffmpeg -y \
  -f lavfi -i "color=c=#111318:s=1080x1920:d=15:r=30" \
  -f lavfi -i "anullsrc=r=44100:cl=stereo" \
  -vf "
scale=1080:1920,
drawbox=x=0:y=0:w=1080:h=1920:color=#0f1115@1:t=fill,
drawbox=x=0:y=260:w=1080:h=10:color=#ff3b3b@1:t=fill:enable='between(t,0,3)',
drawbox=x=0:y=260:w=1080:h=10:color=#3bff7a@1:t=fill:enable='between(t,3,6)',
drawbox=x=0:y=260:w=1080:h=10:color=#ff3b3b@1:t=fill:enable='between(t,6,10)',
drawbox=x=0:y=260:w=1080:h=10:color=#ffd43b@1:t=fill:enable='between(t,10,15)',

drawtext=fontfile='${FONT}':text='WHEN YOU FIX':fontcolor=white:fontsize=96:x=(w-text_w)/2:y=420:enable='between(t,0,3)',
drawtext=fontfile='${FONT}':text='ONE BUG':fontcolor=#ff4d4d:fontsize=140:x=(w-text_w)/2:y=540:enable='between(t,0,3)',
drawtext=fontfile='${FONT}':text='(confidence 100%)':fontcolor=#aaaaaa:fontsize=52:x=(w-text_w)/2:y=720:enable='between(t,0.5,3)',

drawtext=fontfile='${FONT}':text='PRODUCTION\:':fontcolor=white:fontsize=90:x=(w-text_w)/2:y=380:enable='between(t,3,6)',
drawtext=fontfile='${FONT}':text='BUG FOUND':fontcolor=#7CFF6B:fontsize=120:x=(w-text_w)/2:y=500:enable='between(t,3.2,6)',
drawtext=fontfile='${FONT}':text='\"easy fix\"':fontcolor=#dddddd:fontsize=64:x=(w-text_w)/2:y=660:enable='between(t,3.8,6)',

drawtext=fontfile='${FONT}':text='I FIXED IT':fontcolor=#3bff7a:fontsize=130:x=(w-text_w)/2:y=420:enable='between(t,6,8.2)',
drawtext=fontfile='${FONT}':text='NAILED IT 😤':fontcolor=white:fontsize=80:x=(w-text_w)/2:y=600:enable='between(t,6.5,8.2)',

drawtext=fontfile='${FONT}':text='3 NEW BUGS':fontcolor=#ff4d4d:fontsize=130:x=(w-text_w)/2:y=380:enable='between(t,8.2,12)',
drawtext=fontfile='${FONT}':text='SPAWNED':fontcolor=#ff4d4d:fontsize=150:x=(w-text_w)/2:y=520:enable='between(t,8.5,12)',
drawtext=fontfile='${FONT}':text='WHY.':fontcolor=white:fontsize=110:x=(w-text_w)/2:y=740:enable='between(t,9.5,12)',

drawtext=fontfile='${FONT}':text='SHIP IT':fontcolor=#ffd43b:fontsize=150:x=(w-text_w)/2:y=450:enable='between(t,12,15)',
drawtext=fontfile='${FONT}':text='ANYWAY':fontcolor=white:fontsize=130:x=(w-text_w)/2:y=620:enable='between(t,12.4,15)',
drawtext=fontfile='${FONT}':text='#devlife':fontcolor=#888888:fontsize=54:x=(w-text_w)/2:y=820:enable='between(t,13,15)',

drawbox=x=140:y=1100:w=800:h=520:color=#1a1d24@1:t=fill,
drawbox=x=140:y=1100:w=800:h=520:color=#333844@1:t=6,

drawtext=fontfile='${FONT}':text='  O':fontcolor=white:fontsize=90:x=470:y=1180:enable='between(t,0,8.2)',
drawtext=fontfile='${FONT}':text=' /|\\\\':fontcolor=white:fontsize=90:x=440:y=1260:enable='between(t,0,8.2)',
drawtext=fontfile='${FONT}':text=' / \\\\':fontcolor=white:fontsize=90:x=445:y=1340:enable='between(t,0,8.2)',
drawtext=fontfile='${FONT}':text='[BUG]':fontcolor=#7CFF6B:fontsize=70:x=700:y=1280:enable='between(t,3,6)',
drawtext=fontfile='${FONT}':text='x_X':fontcolor=white:fontsize=90:x=470:y=1180:enable='between(t,8.2,12)',
drawtext=fontfile='${FONT}':text=' /|\\\\':fontcolor=white:fontsize=90:x=440:y=1260:enable='between(t,8.2,12)',
drawtext=fontfile='${FONT}':text=' / \\\\':fontcolor=white:fontsize=90:x=445:y=1340:enable='between(t,8.2,12)',
drawtext=fontfile='${FONT}':text='BUG':fontcolor=#ff4d4d:fontsize=70:x=220:y=1200:enable='between(t,8.2,12)',
drawtext=fontfile='${FONT}':text='BUG':fontcolor=#ff4d4d:fontsize=70:x=760:y=1200:enable='between(t,8.6,12)',
drawtext=fontfile='${FONT}':text='BUG':fontcolor=#ff4d4d:fontsize=70:x=700:y=1460:enable='between(t,9,12)',

drawtext=fontfile='${FONT}':text='  O':fontcolor=white:fontsize=90:x=620:y=1220:enable='between(t,12,15)',
drawtext=fontfile='${FONT}':text=' /|':fontcolor=white:fontsize=90:x=600:y=1300:enable='between(t,12,15)',
drawtext=fontfile='${FONT}':text=' / \\\\':fontcolor=white:fontsize=90:x=605:y=1380:enable='between(t,12,15)',
drawtext=fontfile='${FONT}':text='->':fontcolor=#ffd43b:fontsize=80:x=760:y=1300:enable='between(t,12.5,15)'
" \
  -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -r 30 -t 15 -c:a aac -b:a 128k -shortest "$OUT"

echo "DONE:$OUT"
