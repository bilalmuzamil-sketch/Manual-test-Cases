<?php // runs the code's own COUNT rule on example messages
$src=file_get_contents('/tmp/coach/src/app/Services/Assistants/LineBuilderV2Assistant.php'); preg_match("/COUNT_PATTERN = '(.*)';/",$src,$m); $P=str_replace("\\\\","\\",$m[1]);
foreach(file('php://stdin',FILE_IGNORE_NEW_LINES) as $t){ echo str_pad($t,75),' -> ',preg_match($P,$t,$x)?$x[1]:'-',"\n"; }
