/* شخصيات قطيفي ديل: صور 3D مصنوعة للعبة */
const CH=(i,e)=>`<i class="chr f-${i}-${e==='love'?'happy':e}"></i>`;
/* 18 لاعب كمبيوتر */
const NPC=[
 {n:'سالم',e:'Salem'},{n:'نورة',e:'Noura',f:1},{n:'فيصل',e:'Faisal'},
 {n:'ليلى',e:'Layla',f:1},{n:'مروان',e:'Marwan'},{n:'زينب',e:'Zainab',f:1},
 {n:'إبراهيم',e:'Ibrahim'},{n:'ريم',e:'Reem',f:1},{n:'مشعل',e:'Mishal'},
 {n:'هند',e:'Hind',f:1},{n:'ناصر',e:'Nasser'},{n:'سارة',e:'Sarah',f:1},
 {n:'طلال',e:'Talal'},{n:'مريم',e:'Maryam',f:1},{n:'حمزة',e:'Hamza'},
 {n:'دانة',e:'Dana',f:1},{n:'يوسف',e:'Yousef'},{n:'عبدالله',e:'Abdullah'}];
/* تعبير كل شخصية وهي مرتاحة */
const IDLE=['smug','calm','cool','think','wink','smug','calm','wink','angry','cool','think','calm','smug','calm','cool','happy','sleep','calm','calm'];
const ME={};
