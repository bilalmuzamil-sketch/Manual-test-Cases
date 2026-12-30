<?php require "poly.php"; $R='/home/user/shopview-shopcoach/app/';
eval('namespace App\Services\Assistants; class LineBuilderV2Assistant { const LOOK_LINE_PATTERN="/^(?:diagnose|inspect|check|investigate|troubleshoot|test)\b/i"; }');
require $R.'Services/Assistants/FreshWorkScope.php'; use App\Services\Assistants\FreshWorkScope as F;
foreach(json_decode(file_get_contents($argv[1]),true) as [$m,$ls]){ $L=array_map(fn($x)=>['name'=>$x[0],'source'=>$x[1],'description'=>'','short_name'=>null,'quantity'=>$x[2]??1,'existingLine'=>null,'relatedTo'=>null,'waitsFor'=>null],$ls);
 echo $m,"\n   IN  ",implode(' | ',array_column($L,'name')),"\n   OUT ",implode(' | ',array_map(fn($l)=>$l['name'].($l['quantity']>1?' x'.$l['quantity']:''),F::from($m)->resolve($L))),"\n"; }
