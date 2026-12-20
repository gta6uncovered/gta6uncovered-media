set -e
SRC=/home/claude/gta6uncovered-media/videos/hb
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
i=0
while IFS='|' read -r f label; do
 i=$((i+1)); n=$(printf %02d $i)
 printf "$label" > t$n.txt; printf '%s' "$i / 10" > c$n.txt
 ffmpeg -nostdin -y -loglevel error -i $SRC/$f.mp4 -filter_complex "[0:v]split[a][b];[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=12:2,scale=1920:1080,eq=brightness=-0.25[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,drawtext=fontfile=$FONT:textfile=c$n.txt:x=60:y=380:fontsize=64:fontcolor=0xFFC832,drawtext=fontfile=$FONT:textfile=t$n.txt:x=60:y=470:fontsize=34:fontcolor=white:line_spacing=12,drawtext=fontfile=$FONT:text='HIDDEN BUILD':x=w-tw-60:y=60:fontsize=30:fontcolor=white@0.8,format=yuv420p[v]" -map "[v]" -map 0:a -r 30 -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 128k -ar 44100 -ac 2 tmp.mp4 && mv tmp.mp4 s$n.mp4
done <<'L'
b002_crane|Why cranes are UNLOCKED\nbefore a storm
h003_yakhchal|Ice in the desert\nwith no electricity
d001_roof_tank|Your roof can fill a\n5,000 L tank in one storm
h001_falaj|3,000-year-old water\nchannels with no pumps
g001_dubai|Dubai: creek village\nto 828 m in 200 years
b003_cube|Why builders crush\nperfect concrete
d003_ac_bus_stop|Dubai's air-conditioned\nbus stops
g002_coral_fort|Dubai's oldest building\ncame from the sea
g003_shibam|Skyscrapers\nmade of mud
b005_gaps|Why your floor tiles\nhave gaps on purpose
L
printf '10 HIDDEN ENGINEERING SECRETS' > i1.txt; printf 'Dubai, the desert and your own home' > i2.txt
ffmpeg -nostdin -y -loglevel error -f lavfi -i color=c=0x14181f:s=1920x1080:r=30:d=3 -f lavfi -i anullsrc=r=44100:cl=stereo -t 3 -vf "drawtext=fontfile=$FONT:textfile=i1.txt:x=(w-tw)/2:y=440:fontsize=78:fontcolor=0xFFC832,drawtext=fontfile=$FONT:textfile=i2.txt:x=(w-tw)/2:y=560:fontsize=40:fontcolor=white,format=yuv420p" -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 128k -ar 44100 -ac 2 -shortest s00.mp4
ls s*.mp4 | sort | sed "s/^/file '/;s/$/'/" > list.txt
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i list.txt -c copy lf002_tmp.mp4 && mv lf002_tmp.mp4 lf002_hidden_engineering_10.mp4
echo DONE
