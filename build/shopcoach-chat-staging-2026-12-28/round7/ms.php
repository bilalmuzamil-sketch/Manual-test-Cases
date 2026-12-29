<?php
$src=file_get_contents($argv[1]); $src=preg_replace('/^<\?php.*?final class MoneyScrub/s','class MoneyScrub',$src,1); eval($src);
$m=null; foreach((new ReflectionClass('MoneyScrub'))->getMethods() as $x) if($x->isPublic()&&$x->isStatic()) {$m=$x->getName();break;}
foreach(array_filter(array_map('trim',file($argv[2]))) as $t){ $o=MoneyScrub::text($t); if($o!==$t) echo "HIDE  $t\n      -> $o\n"; else $k=($k??0)+1; } echo "ok: ".($k??0)."\n";
