<?php
if(!function_exists('array_any')){function array_any($a,$f){foreach($a as $k=>$v)if($f($v,$k))return true;return false;}}
if(!function_exists('array_all')){function array_all($a,$f){foreach($a as $k=>$v)if(!$f($v,$k))return false;return true;}}
