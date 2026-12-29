<?php namespace Illuminate\Support; class Str{static function afterLast($s,$x){$p=strrpos($s,$x);return $p===false?$s:substr($s,$p+strlen($x));}}
namespace T; function array_last($a){return $a?end($a):null;} use Illuminate\Support\Str;
$src=file_get_contents('/tmp/coach/src/app/CoachEngine/LineBuilder/Application/Service/PlanComposer.php'); $c='';
foreach(['partKey','samePart','partWords','partNamesOverlap'] as $f){ if(preg_match('/    (?:public|private) static function '.$f.'\(.*?\n    \}/s',$src,$m)) $c.=str_replace('private','public',$m[0])."\n"; }
preg_match_all('/    (?:private|public) const (?:string|array) \w+ = .*?;\n/s',$src,$k);
file_put_contents('/tmp/coach/q/pc.php',"<?php namespace T; class PlanComposer{\n".$c."}\n"); require '/tmp/coach/q/pc.php';
foreach([['battery','batteries'],['front shock absorber','front shock absorbers'],['brake shoe','brake shoes'],['headlight assembly','headlight assemblies'],['wheel bushing','wheel bushings'],['drive tire','tires'],['pulley','pulleys'],['fuse','fuses'],['torque rod bushing','bushings'],['clutch','clutches'],['belt','belts'],['mirror glass','mirror glasses']] as [$a,$b]) echo "$a / $b: ",var_export(PlanComposer::samePart($a,$b),true),"\n";
