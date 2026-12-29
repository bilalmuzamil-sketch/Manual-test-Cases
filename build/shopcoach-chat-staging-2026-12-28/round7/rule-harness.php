<?php
namespace Prism\Prism\Enums { enum Provider: string { case DeepSeek="DeepSeek"; case DieselLaptops="DieselLaptops"; case Groq="Groq"; case Mistral="Mistral"; case Nhtsa="Nhtsa"; case OpenAI="OpenAI"; case OpenRouter="OpenRouter"; case XAI="XAI"; } }
namespace { if(!function_exists('array_any')){ function array_any($a,$f){foreach($a as $k=>$v) if($f($v,$k)) return true; return false;} function array_all($a,$f){foreach($a as $k=>$v) if(!$f($v,$k)) return false; return true;} function array_find($a,$f){foreach($a as $k=>$v) if($f($v,$k)) return $v; return null;} function array_find_key($a,$f){foreach($a as $k=>$v) if($f($v,$k)) return $k; return null;} function array_first($a){return $a?reset($a):null;} function array_last($a){return $a?end($a):null;} }
spl_autoload_register(function($c){ $f='/tmp/coach/src/'.str_replace(['App\\','\\'],['app/','/'],$c).'.php'; if(str_starts_with($c,'App\\')&&is_file($f)){ require $f; return; } $p=strrpos($c,'\\'); $n=$p?substr($c,0,$p):''; $s=$p?substr($c,$p+1):$c; eval(($n?"namespace $n; ":'').(str_ends_with($s,'Interface')||in_array($s,['ShouldQueue'])?"interface $s {}":"class $s {}")); });
$V='App\\Services\\Assistants\\LineBuilderV2Assistant'; $r=new ReflectionClass($V); $o=$r->newInstanceWithoutConstructor();
function call($o,$r,$m,...$a){ $x=$r->getMethod($m); return $x->invoke($x->isStatic()?null:$o,...$a); }
}
