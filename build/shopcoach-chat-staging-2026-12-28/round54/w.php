<?php
require "poly.php";
$R='/home/user/shopview-shopcoach/app/';
eval('namespace App\Services\Assistants; class LineBuilderV2Assistant { const LOOK_LINE_PATTERN="/^(?:diagnose|inspect|check|investigate|troubleshoot|test)\b/i"; }');
require $R.'Services/Assistants/FreshWorkScope.php'; require $R.'CoachEngine/LineBuilder/Application/Service/DraftReferences.php';
use App\Services\Assistants\FreshWorkScope as F; use App\CoachEngine\LineBuilder\Application\Service\DraftReferences as D;
foreach (file($argv[1],FILE_IGNORE_NEW_LINES) as $m){ if(!$m)continue; $s=F::from($m); echo str_pad($m,78)," => ",($s->wording===$m?'(same)':'"'.$s->wording.'"'); $d=D::mentioned($m); if($d) echo '  MENTIONS '.implode(',',$d); echo "\n"; }
