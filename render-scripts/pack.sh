# grade + convert whatever has been rendered
cd ./out; M=../site/media; mkdir -p $M
G="eq=saturation=1.24:contrast=1.04:gamma=1.10"; GC="eq=saturation=1.1:gamma=1.16:contrast=1.04,hue=h=5"
conv(){ mkdir -p $M/$1; ffmpeg -v error -y -start_number 0 -i $1/%03d.jpg -vf "$2" -c:v libwebp -quality $3 -compression_level 5 -start_number 0 $M/$1/%03d.webp; }
for a in "$@"; do case $a in
 hive) conv hive "$G" 74;; jar) conv jar "eq=saturation=1.3:gamma=1.14:contrast=1.05" 76;; comb) conv comb "$GC" 72;;
 flower|door) ffmpeg -v error -y -framerate 20 -i $a/%03d.jpg -vf "$G,format=yuv420p" -c:v libx264 -crf 21 -preset slow -movflags +faststart $M/$a.mp4; ffmpeg -v error -y -i $a/000.jpg -vf "$G" -c:v libwebp -quality 80 $M/$a.webp;;
 *) ffmpeg -v error -y -i $a.jpg -vf "$G" -c:v libwebp -quality 82 $M/$a.webp;; esac; done; du -sh $M $M/*
