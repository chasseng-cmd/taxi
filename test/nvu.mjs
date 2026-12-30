import{stepsOf,turnOf,near,cum,onLine}from'/tmp/nav.mjs';
const raw=[{distance:300,name:'',maneuver:{type:'depart',modifier:'left'}},{distance:400,name:'شارع الكوفة',maneuver:{type:'turn',modifier:'right'}},{distance:100,name:'',maneuver:{type:'new name',modifier:'straight'}},{distance:200,name:'',maneuver:{type:'roundabout',modifier:'right',exit:2}},{distance:0,name:'',maneuver:{type:'exit roundabout',modifier:'right'}},{distance:0,name:'',maneuver:{type:'arrive'}}];
console.log(stepsOf(raw,1000).map(s=>[s.at,turnOf(s).t,turnOf(s).v]));console.log([950,1200,87,43,5].map(near));
const l=[[32,44],[32.001,44],[32.001,44.001]],C=cum(l);console.log(C,onLine([32.0005,44.0001],l,C));
