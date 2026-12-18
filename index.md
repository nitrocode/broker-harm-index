# Broker Harm Index

How hard is it to get out? We tested real opt-outs in December 2026. Higher score means worse broker. Scores run 0 to 100.

**40 brokers scored** · **Average 66.5** · **9 have no working opt-out** · **5 have no way out at all**

Updated December 17, 2026. Unscored does not mean safe. Our registry holds 1,080 brokers. The real total is higher.

## Worst brokers

1. **CheckThem — 100.** Site parked. No route.
2. **PrivateEye — 100.** Dead links. No route.
3. **TruePeopleSearch.net — 97.** Site down. No route.
4. **Facecheck — 93.** Demands an ID photo.
5. **PimEyes — 93.** Demands ID and a face match.

## What changed since December 6

- Information.com fell 66 to 49. It removed 10 of 12 people.
- Whitepages rose 59 to 69. One removal worked. Four cases hit a template bar.
- UnMask rose 54 to 58. All 12 expunged. The stated route was ignored.
- SearchQuarry rose 54 to 71. Email closed. It redirects to another form.
- NICTUSA rose 51 to 63. The removal link never arrived.
- CourtRecords rose 54 to 58. Many cases closed. Agent deletion is limited.

## Ranked brokers

Click a broker. See each score part, its weight, and its evidence.

<div id="cards"></div>

<style>
#cards{font-family:system-ui,sans-serif}
.card{border:1px solid #ccc;border-radius:10px;padding:10px 14px;margin:8px 0}
.bar{height:12px;background:#eee;border-radius:6px;overflow:hidden}
.fill{height:100%}
.bad{background:#c0392b}.warn{background:#e67e22}.mid{background:#d4ac0d}.ok{background:#229954}
.card summary{cursor:pointer;font-size:1.05em}
table.dim{border-collapse:collapse;margin:8px 0}
table.dim td,table.dim th{border:1px solid #ddd;padding:4px 8px;text-align:left}
.small{color:#555;font-size:.9em}
</style>

<script>
var DIMS=[["Opt-out difficulty",30],["Data breadth",20],["Responsiveness",15],["Persistence",15],["Transparency",10],["Reach",10]];
// name, score, [dims or null], evidence, source URL or "", last verified
var B=[
["CheckThem",100,[10,null,10,null,10,null],"Site parked. Email bounced 11 of 11. No route.","https://checkthem.com","2026-12-06"],
["PrivateEye",100,[10,null,10,null,10,null],"Opt-out links dead. Search redirects away.","https://www.privateeye.com/","2026-12-06"],
["TruePeopleSearch.net",97,[10,null,9,null,10,null],"Site down for days. No route.","https://truepeoplesearch.net/","2026-12-06"],
["Facecheck",93,[9,9,null,null,10,10],"Removal demands an ID photo. Never submitted.","https://facecheck.id","2026-12-06"],
["PimEyes",93,[9,9,null,null,10,10],"Removal demands ID and face match. Never submitted.","https://pimeyes.com","2026-12-06"],
["Searchbug",87,[9,7,null,null,10,10],"Removal demands a card number. Never submitted.","https://www.searchbug.com/","2026-12-06"],
["PeopleByName",86,[10,6,8,null,9,10],"Form needs a Record ID. No record is indexed.","http://www.peoplebyname.com/","2026-12-06"],
["VoterRecords",85,[10,7,6,null,9,10],"No channel removes public records.","https://voterrecords.com/","2026-12-06"],
["Archives",84,[9,6,null,null,10,10],"Removal needs trial signup with a card.","https://archives.com","2026-12-06"],
["BeenVerified",76,[7,8,9,5,8,10],"Email gets a form redirect. Signed emails await human reply. One listing still live Dec 9.","https://www.beenverified.com/svc/optout/search/optouts","2026-12-17"],
["Intelius",75,[7,8,9,5,7,10],"Email blocked. Listing needs suppression tool. Tool found no pilot record. Brands unconfirmed.","https://www.intelius.com","2026-12-13"],
["ZoomInfo",71,[8,7,9,5,8,4],"Human check failed many times. Privacy inbox unmonitored.","https://www.zoominfo.com","2026-12-06"],
["SearchQuarry",71,[7,7,8,5,6,10],"Email route closed Dec 7. It redirects to another form.","https://searchquarry.com","2026-12-07"],
["Peoplefinders",70,[7,8,4,5,9,10],"Single-use links die on reload. Form demands street address.","https://www.peoplefinders.com","2026-12-06"],
["Spokeo",69,[5,8,3,10,8,10],"Display removal only. One removed record returned. Latest case removed Dec 8.","https://www.spokeo.com","2026-12-08"],
["Whitepages",69,[7,8,5,5,7,10],"One listing verified gone. Four cases hit a template bar Dec 15. State list excludes MA and NY.","https://www.whitepages.com","2026-12-15"],
["FamilyTreeNow",67,[6,8,7,5,5,10],"Some outcomes arrived. Four wait. Four blocked by state.","https://www.familytreenow.com","2026-12-11"],
["Instant Checkmate",66,[5,8,8,5,6,10],"Email sent. No reply. Listing may need suppression tool.","https://www.instantcheckmate.com","2026-12-13"],
["Arrests.org",66,[5,7,8,5,7,10],"Old email bounced. Email covers account data only.","https://pennsylvaniaarrests.org","2026-12-06"],
["FastPeopleSearch",64,[6,8,4,5,6,10],"Three submissions per day. Two no-record outcomes Dec 13. One case in progress.","https://www.fastpeoplesearch.com","2026-12-13"],
["TruePeopleSearch.com",64,[6,8,4,5,6,10],"Two-stage form. Links die in 24 hours.","https://truepeoplesearch.com","2026-12-06"],
["NICTUSA",63,[5,7,7,5,6,10],"Removal link email never arrived. Contact form sent Dec 11. No reply yet.","https://nictusa.com","2026-12-12"],
["Private Records",63,[6,7,5,5,6,10],"Email closed. Form needs birth date. Two no-record outcomes.","","2026-12-15"],
["Ancestry",63,[6,6,8,5,6,7],"Ticket made. Promised reply never arrived. Support email dead.","https://ancestry.com","2026-12-13"],
["Social Catfish",62,[5,7,7,5,5,10],"Email sent. One ticket receipt only.","https://socialcatfish.com","2026-12-06"],
["CheckPeople",62,[6,7,5,5,5,10],"Pilot found no record. Other emails await reply. Form needs birth date.","https://www.checkpeople.com","2026-12-12"],
["CourtRecords.us",58,[6,7,2,5,5,10],"Many cases closed Dec 14. Agent opt-out passed. Agent deletion was direct-only in one state.","https://courtrecords.us","2026-12-15"],
["UnMask",58,[6,8,4,0,8,10],"All 12 expunged. Stated route was ignored. Follow-up email was required. Two listings verified gone.","https://unmask.com","2026-12-15"],
["MyLife",56,[5,8,2,5,4,10],"Email route worked. Seven deletions confirmed.","https://www.mylife.com","2026-12-06"],
["Classmates",55,[6,5,5,5,5,7],"No membership located. It asks for locator details.","https://www.classmates.com/","2026-12-15"],
["Acxiom",54,[5,5,8,5,5,4],"Email sent. No reply.","https://www.acxiom.com","2026-12-13"],
["PeoplefindersDaaS",54,[5,5,8,5,5,4],"Email sent. No reply.","","2026-12-06"],
["Information.com",49,[5,8,2,0,5,10],"Removed 10 of 12 people. Two cases pending. One page verified gone.","https://information.com","2026-12-15"],
["PropertyRecs",48,[4,6,2,5,3,10],"Portal removed the record. Receipt shown.","https://www.propertyrecs.com/","2026-12-06"],
["LicenseData",46,[0,3,10,null,8,10],"No listings found. Every email demands a listing URL.","https://licensedata.org","2026-12-06"],
["UNPAN",44,[3,6,2,5,3,10],"Form found and removed the profile.","https://unpan.org","2026-12-06"],
["ThisNation",44,[3,6,2,5,3,10],"Form and email removed the record.","https://thisnation.com","2026-12-06"],
["FamilySearch",43,[4,5,3,null,3,7],"Form plus verification link. No record found.","https://www.familysearch.org/en/united-states/","2026-12-06"],
["DeepSync",43,[4,5,4,5,3,4],"Form issued a request ID. Processing takes 15 business days.","https://deepsync.com","2026-12-06"],
["ArrestFacts",42,[0,3,8,null,8,10],"No record on successor site. Old email bounced.","https://arrestfacts.com","2026-12-06"]
];
function band(s){return s>=80?"bad":s>=65?"warn":s>=50?"mid":"ok";}
var html="";
B.forEach(function(b,i){
  var totalW=0; b[2].forEach(function(d,j){if(d!==null)totalW+=DIMS[j][1];});
  var rows="";
  b[2].forEach(function(d,j){
    if(d===null){rows+="<tr><td>"+DIMS[j][0]+"</td><td>"+DIMS[j][1]+"%</td><td>no evidence</td><td>—</td></tr>";}
    else{var pts=(d/10*DIMS[j][1]/totalW*100).toFixed(1);
      rows+="<tr><td>"+DIMS[j][0]+"</td><td>"+DIMS[j][1]+"%</td><td>"+d+" / 10</td><td>"+pts+" pts</td></tr>";}
  });
  var src=b[4]?'<a href="'+b[4]+'">Broker source</a>':"No source URL on file";
  html+='<details class="card"><summary><strong>'+(i+1)+". "+b[0]+" — "+b[1]+'</strong></summary>'
    +'<div class="bar"><div class="fill '+band(b[1])+'" style="width:'+b[1]+'%"></div></div>'
    +"<p>"+b[3]+"</p>"
    +'<table class="dim"><tr><th>Part</th><th>Weight</th><th>Score</th><th>Adds</th></tr>'+rows+"</table>"
    +'<p class="small">'+src+" · Last verified "+b[5]+"</p></details>";
});
document.getElementById("cards").innerHTML=html;
</script>

## Tested, not scored

Evidence is too thin for a fair score.

- **SearchPeopleFree.com:** Live listings show street address. Agent route is unclear.
- **SearchPeopleFree.net:** Site was down. It may differ from the .com site.
- **SpyFly:** Form plus email code. Pilot found no record.
- **PeopleConnect:** Tool needs birth date and address. Pilot found no record.
- **TruthFinder, EasyBackgroundChecks:** Same tool as Intelius. Brands unconfirmed.

## All 1,080 brokers

Search the full registry. Unscored means not yet tested.

<div id="all-brokers">
<label>Search: <input type="text" id="q" placeholder="Broker, website, or category"></label>
<label>Coverage:
<select id="cov"><option value="">All</option><option value="scored">Scored</option><option value="not yet tested">Not yet tested</option></select>
</label>
<p id="count"></p>
<table id="all-table">
<thead><tr><th>Broker</th><th>Source</th><th>Category</th><th>Method</th><th>Coverage</th></tr></thead>
<tbody id="all-body"></tbody>
</table>
<noscript><p>Enable JavaScript to search. Full data: data/brokers-all.csv.</p></noscript>
</div>
<script>
(function(){
  function parseCSV(t){var rows=[],row=[],cur="",q=false;
    for(var i=0;i<t.length;i++){var c=t[i];
      if(q){if(c==='"'){if(t[i+1]==='"'){cur+='"';i++;}else q=false;}else cur+=c;}
      else if(c==='"')q=true;
      else if(c===","){row.push(cur);cur="";}
      else if(c==="\n"){row.push(cur);rows.push(row);row=[];cur="";}
      else if(c!=="\r")cur+=c;}
    if(cur||row.length){row.push(cur);rows.push(row);}return rows;}
  function esc(s){return String(s||"").replace(/&/g,"&amp;").replace(/</g,"&lt;");}
  var all=[];
  fetch("data/brokers-all.csv").then(function(r){return r.text();}).then(function(t){
    all=parseCSV(t).slice(1).filter(function(r){return r[0];});render();});
  function render(){
    var q=document.getElementById("q").value.toLowerCase();
    var cov=document.getElementById("cov").value,html="",n=0;
    all.forEach(function(r){
      if(q&&(r[0]+" "+r[1]+" "+r[2]).toLowerCase().indexOf(q)===-1)return;
      if(cov&&r[9]!==cov)return;n++;
      var src=r[1]?'<a href="'+(r[1].indexOf("http")===0?r[1]:"https://"+r[1])+'">'+esc(r[1])+"</a>":"—";
      html+="<tr><td>"+esc(r[0])+"</td><td>"+src+"</td><td>"+esc(r[2])+"</td><td>"+esc(r[7])+"</td><td>"+esc(r[9])+"</td></tr>";});
    document.getElementById("all-body").innerHTML=html;
    document.getElementById("count").textContent="Showing "+n+" of "+all.length+" brokers.";}
  document.getElementById("q").addEventListener("input",render);
  document.getElementById("cov").addEventListener("change",render);
})();
</script>

## How scores work

Six parts. Difficulty 30%. Breadth 20%. Responsiveness 15%. Persistence 15%. Transparency 10%. Reach 10%.

No evidence means no score for that part. We rescale the rest. Full rules: [methodology](methodology.md). Data: [brokers.csv](data/brokers.csv).
