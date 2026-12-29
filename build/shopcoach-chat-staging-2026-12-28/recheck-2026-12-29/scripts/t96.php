<?php
if(!function_exists("array_any")){ function array_any($a,$f){foreach($a as $k=>$v) if($f($v,$k)) return true; return false;} function array_all($a,$f){foreach($a as $k=>$v) if(!$f($v,$k)) return false; return true;} function array_find($a,$f){foreach($a as $k=>$v) if($f($v,$k)) return $v; return null;} function array_find_key($a,$f){foreach($a as $k=>$v) if($f($v,$k)) return $k; return null;} }
spl_autoload_register(function($c){ $f=__DIR__.'/cs/app/'.str_replace(['App\\','\\'],['','/'],$c).'.php'; if(is_file($f)) require $f; });
$P='App\\CoachEngine\\LineBuilder\\Application\\Service\\PlanQuestions';
function t($P,$msg,$draft,$repair,$q){ $parsed=['lines'=>[['name'=>$draft],['name'=>$repair]]]; $r=$P::diagnosisInSplit($parsed,[0,1],[1],$q,$msg); printf("%-60s | %-50s => %s\n",substr($msg,0,60),$draft,$r===null?'NOT recognised, a second diagnosis is added':'recognised, no double'); }
$b='maybe a stuck caliper. Diagnose it or replace the caliper';
t($P,"Truck pulls to the left when braking, $b",'Diagnose truck pulling to the left when braking','Replace the caliper','Diagnose truck pulling to the left when braking');
t($P,"Truck pulls to the left when braking, $b",'Diagnose truck pulls to the left when braking','Replace the caliper','Diagnose truck pulls to the left when braking');
t($P,"Truck pulls to the left when braking, $b",'Diagnose truck pulls to the left when braking','Replace the caliper','Diagnose the left pull under braking');
t($P,"Battery drains overnight, maybe the alternator. Diagnose it or replace the alternator",'Diagnose battery drain','Replace alternator','Diagnose battery drain');
t($P,"Engine knocks on cold start, maybe an injector. Diagnose it or replace the injector",'Diagnose engine knocking on cold start','Replace the injector','Diagnose engine knocking on cold start');
t($P,"Transmission slips in high gear, maybe the clutch. Diagnose it or replace the clutch",'Diagnose transmission slipping in high gear','Replace the clutch','Diagnose transmission slipping in high gear');
