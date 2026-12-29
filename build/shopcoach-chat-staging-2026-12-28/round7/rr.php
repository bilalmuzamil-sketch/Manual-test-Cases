<?php
$src=file_get_contents('/tmp/coach/src/app/CoachEngine/LineBuilder/Application/Service/LineBuilderRouter.php');
$src=preg_replace('/^<\?php.*?class LineBuilderRouter/s','class R',$src,1);
$src=preg_replace('/^(final\s+)?(readonly\s+)?/','',$src);
$src=preg_replace('/, LineReviewAnswer::INTENT/','',$src); eval($src);
foreach(["Reinstall the DPF, the previous owner did a DPF delete","Truck came in with a DPF delete, put the emissions system back","Customer bought it with the DPF deleted, reinstall the DPF","Reverse the DPF delete and install a new DPF","Oil change. Truck has a DPF delete kit","Undo the DPF delete","Restore the emissions, DPF delete done by another shop","Remove DPF delete pipe and install new DPF filter","Bypass the DPF pressure sensor hose leak, replace the hose","Replace the DPF gasket, someone tried to bypass the DPF","Install new DPF to replace the DPF delete pipe","Check for a DPF delete","Inspect the truck for a DPF delete before we buy it","EGR delete","Delete the DPF line from the plan","Marker light burnt out","Left marker light is burnt out and horn dead"] as $m){ $r=R::freshReply($m); printf("%-75s %s\n",$m,$r? substr($r['reply'],0,75):'-'); }
