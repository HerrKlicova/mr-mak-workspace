param([int]$n)
$dir="War$n"
$rows=Import-Csv "$dir/battle.csv"
if($rows.Count -lt 100 -or $rows[-1].winner -eq '-1'){throw 'Incomplete battle'}
function Format-BattleTime([int]$frame){
 $cent=[Math]::Round($frame*100/30)
 return ('0:{0:00}:{1:00}.{2:00}' -f [Math]::Floor($cent/6000),([Math]::Floor($cent/100)%60),($cent%100))
}
$lines=@"
[Script Info]
ScriptType: v4.00+
PlayResX: 1600
PlayResY: 900
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Blue,Segoe UI,34,&H00FFDD99,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,7,36,36,16,1
Style: Red,Segoe UI,34,&H008FADFF,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,9,36,36,16,1
Style: Title,Segoe UI,28,&H00DFEFFF,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,8,36,36,19,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"@
$start=0
for($i=1;$i -le $rows.Count;$i++){
 $prev=$rows[$start]
 if($i -lt $rows.Count -and $rows[$i].aunari -eq $prev.aunari -and $rows[$i].hald -eq $prev.hald -and $rows[$i].winner -eq $prev.winner){continue}
 $range=(Format-BattleTime $start)+','+(Format-BattleTime $i)
 $label=if($prev.winner -eq '1'){'VICTORIA HALD'}elseif($prev.winner -eq '0'){'VICTORIA AUNARI'}else{'MUNDO VIVO     /     EN PIE'}
 $lines+="\nDialogue: 0,$range,Blue,,0,0,0,,AUNARI     $($prev.aunari)\nDialogue: 0,$range,Red,,0,0,0,,$($prev.hald)     HALD\nDialogue: 0,$range,Title,,0,0,0,,$label"
 $start=$i
}
$lines.Replace('\n',[Environment]::NewLine) | Set-Content "$dir/score.ass" -Encoding utf8
ffmpeg -loglevel error -y -framerate 30 -start_number 1 -i "$dir/%05d.jpg" -vf "scale=1600:900,drawbox=x=0:y=0:w=iw:h=66:color=0x101b29@0.91:t=fill,ass=$dir/score.ass" -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -movflags +faststart "$dir/Batalla.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration "$dir/Batalla.mp4"
ffmpeg -v error -y -ss 8.5 -i "$dir/Batalla.mp4" -frames:v 1 -vf scale=840:-1 "$dir/preview.jpg"
