<?php
// Stand-in for the paid Nova package: only passes values through, holds no access rules.
spl_autoload_register(function ($c) {
  if (!str_starts_with($c,'Laravel\\Nova\\')) return; $p=strrpos($c,'\\'); $ns=substr($c,0,$p); $n=substr($c,$p+1);
  if ($c==='Laravel\\Nova\\Fields\\ActionFields') eval('namespace '.$ns.'; class ActionFields extends \\Illuminate\\Support\\Fluent { public function __construct($a=[],$b=[]){ parent::__construct(is_array($a)?$a:$a->all()); } }');
  elseif ($c==='Laravel\\Nova\\Actions\\ActionResponse') eval('namespace '.$ns.'; class ActionResponse implements \\JsonSerializable { public function __construct(public array $d=[]){} public function jsonSerialize(): array { return $this->d; } }');
  elseif ($c==='Laravel\\Nova\\Actions\\Action') eval('namespace '.$ns.'; class Action implements \\JsonSerializable { public $resource; public $confirmText=""; public function confirmText($t){$this->confirmText=$t; return $this;} public function jsonSerialize(): array { return ["name"=>$this->name??"","confirmText"=>$this->confirmText]; } public static function danger($m){ return new ActionResponse(["danger"=>$m]); } public static function message($m){ return new ActionResponse(["message"=>$m]); } public static function openInNewTab($u){ return new ActionResponse(["redirect"=>(object)["url"=>$u,"openInNewTab"=>true]]); } public function canSee($c){return $this;} public function __call($m,$a){return $this;} }');
  elseif (preg_match('/Nova\\\\Http\\\\Middleware/',$c)) eval("namespace $ns; class $n { public function handle(\$r,\$next){ return \$next(\$r); } }");
  else eval("namespace $ns; class $n { public function __construct(...\$a){} public static function make(...\$a){return new static(...\$a);} public function __call(\$m,\$a){return \$this;} public static function __callStatic(\$m,\$a){return new static;} }");
});
