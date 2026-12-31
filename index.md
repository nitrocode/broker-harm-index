# Broker Harm Index

How hard is it to get out? We tested real opt-outs in December 2026.

**Grade score runs 0 to 100. Higher is better.** Grade score = 100 minus harm index. A is 90 plus. B is 80 plus. C is 70 plus. D is 60 plus. F is below 60.

**40 brokers scored. All 40 grade F. Average grade score is 33.5.** Nine have no working opt-out. Five have no way out at all.

Updated December 18, 2026. Registry holds 1,083 brokers. The real total is higher. Unscored does not mean safe.

## Our three goals

1. **Compile all brokers.** One open list. Anyone can add a broker.
2. **Opt out from all of them.** Slow the bleed, one route at a time.
3. **Work with government.** Stop the bleed with one-request deletion law.

## How grades work

Grade score is 100 minus harm index. Higher is better. A is 90 to 100. B is 80 to 89. C is 70 to 79. D is 60 to 69. F is below 60.

Six harm parts make the harm index:

| Harm part | Weight |
|---|---:|
| Opt-out difficulty | 30% |
| Data breadth | 20% |
| Responsiveness | 15% |
| Persistence | 15% |
| Transparency | 10% |
| Reach | 10% |

Each part runs 0 to 10 harm. No evidence means no score for that part. We rescale the rest. Untested never means no route.

**Why only 40 scored?** A grade needs a real opt-out run. Forty brokers have that evidence. The other 1,043 wait for a pilot test. Many are non-US, B2B, duplicates, or lack a route. Each unscored row states why, and the next step. That reason is derived from registry fields. It is not verified per broker.

Full rules: [methodology](methodology.md).

## Ranked brokers, worst first

Click a broker. See grade parts, evidence, and discovery source.

<div id="cards"></div>

<style>
#cards{font-family:system-ui,sans-serif}
.card{border:1px solid #ccc;border-radius:10px;padding:10px 14px;margin:8px 0}
.bar{height:12px;background:#eee;border-radius:6px;overflow:hidden}
.fill{height:100%}
.bad{background:#c0392b}.warn{background:#e67e22}.mid{background:#d4ac0d}.ok{background:#229954}
.card summary{cursor:pointer;font-size:1.05em}
.grade{display:inline-block;min-width:1.6em;text-align:center;border-radius:6px;color:#fff;padding:1px 6px}
table.dim{border-collapse:collapse;margin:8px 0}
table.dim td,table.dim th{border:1px solid #ddd;padding:4px 8px;text-align:left}
.small{color:#555;font-size:.9em}
#all-table{font-size:.85em}
</style>

<script>
var DIMS=[["difficulty","Opt-out difficulty",30],["breadth","Data breadth",20],
["responsiveness","Responsiveness",15],["persistence","Persistence",15],
["transparency","Transparency",10],["reach","Reach",10]];
function esc(s){return String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function band(g){return g<25?"bad":g<40?"warn":g<60?"mid":"ok";}
function yn(v){return v?"yes":"—";}
fetch("data/brokers.json").then(function(r){if(!r.ok)throw new Error(r.status);return r.json();}).then(function(d){
  var brokers=Array.isArray(d)?d:d.brokers;
  var scored=brokers.filter(function(b){return b.coverage==="scored";});
  var html="";
  scored.forEach(function(b,i){
    var totalW=0; DIMS.forEach(function(dim){if(b.dimensions[dim[0]]!==null)totalW+=dim[2];});
    var rows="";
    DIMS.forEach(function(dim){
      var v=b.dimensions[dim[0]];
      if(v===null)rows+="<tr><td>"+dim[1]+"</td><td>"+dim[2]+"%</td><td>no evidence</td><td>—</td></tr>";
      else rows+="<tr><td>"+dim[1]+"</td><td>"+dim[2]+"%</td><td>"+v+" / 10 harm</td><td>+"+(v/10*dim[2]/totalW*100).toFixed(1)+" harm pts</td></tr>";
    });
    var web=b.website?'<a href="'+(b.website.indexOf("http")===0?b.website:"https://"+b.website)+'">Website</a>':"No website on file";
    var o=b.opt_out;
    html+='<details class="card"><summary><span class="grade '+band(b.grade_score)+'">'+b.grade+"</span> <strong>"
      +(i+1)+". "+esc(b.name)+" — "+b.grade_score+"/100</strong>"
      +(b.no_way_out?" (no way out)":"")+"</summary>"
      +'<div class="bar"><div class="fill '+band(b.grade_score)+'" style="width:'+b.grade_score+'%"></div></div>'
      +"<p>"+esc(b.evidence)+"</p>"
      +(b.evidence_note?"<p>"+esc(b.evidence_note)+"</p>":"")
      +'<table class="dim"><tr><th>Part</th><th>Weight</th><th>Score</th><th>Adds</th></tr>'+rows+"</table>"
      +'<p class="small">Harm index '+b.harm_index+" · Grade score 100 − "+b.harm_index+" = "+b.grade_score
      +" · Search visible: "+b.search_visible
      +" · Opt-out method: "+esc(o.method)+" · Email scope: "+esc(o.email_scope)+"</p>"
      +'<p class="small">'+web+" · Discovered via: "+esc(b.discovered_via.join(", "))
      +" · Last verified "+esc(b.last_verified)+"</p></details>";
  });
  document.getElementById("cards").innerHTML=html;
  window.__brokers=brokers;
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",renderTable);
  else renderTable();
}).catch(function(e){
  document.getElementById("cards").innerHTML="<p>Broker data failed to load. Reload the page.</p>";
});
var PAGE_SIZE=50,page=1;
function setPage(p){page=p;renderTable();}
function resetPage(){page=1;renderTable();}
function renderTable(){
  var all=window.__brokers||[];
  var q=document.getElementById("q").value.toLowerCase();
  var cov=document.getElementById("cov").value;
  var sv=document.getElementById("sv").value;
  var match=all.filter(function(b){
    if(q&&(b.name+" "+b.website+" "+b.category+" "+b.discovered_via.join(" ")).toLowerCase().indexOf(q)===-1)return false;
    if(cov&&b.coverage!==cov)return false;
    if(sv&&b.search_visible!==sv)return false;
    return true;
  });
  var pages=Math.max(1,Math.ceil(match.length/PAGE_SIZE));
  if(page>pages)page=pages;
  if(page<1)page=1;
  var html="",start=(page-1)*PAGE_SIZE;
  match.slice(start,start+PAGE_SIZE).forEach(function(b){
    var o=b.opt_out;
    var web=b.website?'<a href="'+(b.website.indexOf("http")===0?b.website:"https://"+b.website)+'">'+esc(b.website)+"</a>":"—";
    html+="<tr><td>"+esc(b.name)+"</td><td>"+(b.grade?b.grade+" "+b.grade_score:"—")+"</td><td>"+web
      +"</td><td>"+esc(b.discovered_via.join(", "))+"</td><td>"+esc(b.category)
      +"</td><td>"+esc(o.method)+"</td><td>"+yn(o.email)+"</td><td>"+yn(o.form)+"</td><td>"+yn(o.phone)
      +"</td><td>"+yn(o.mail)+"</td><td>"+yn(o.account)+"</td><td>"+esc(o.email_scope)
      +"</td><td>"+b.search_visible+"</td><td>"+b.coverage+"</td><td>"
      +esc(b.why_not_scored||b.next_step)+"</td></tr>";
  });
  document.getElementById("all-body").innerHTML=html;
  var end=Math.min(start+PAGE_SIZE,match.length);
  document.getElementById("count").textContent=match.length
    ?"Showing "+(start+1)+" to "+end+" of "+match.length+" matching, "+all.length+" total."
    :"No brokers match. "+all.length+" total.";
  document.getElementById("pager").innerHTML=
    '<button type="button" onclick="setPage(page-1)"'+(page<=1?" disabled":"")+">Previous</button> "
    +"Page "+page+" of "+pages+" "
    +'<button type="button" onclick="setPage(page+1)"'+(page>=pages?" disabled":"")+">Next</button>";
  document.getElementById("pager2").innerHTML=document.getElementById("pager").innerHTML;
}
</script>

## Tested, not scored

Evidence is too thin for a fair grade.

- **SearchPeopleFree.com:** Search shows street address. Agent route is unclear.
- **SearchPeopleFree.net:** Site was down. It may differ from the .com site.
- **SpyFly:** Form plus email code. Pilot found no record.
- **PeopleConnect:** Tool needs birth date and address. Pilot found no record.

## All 1,083 brokers

Search the full registry. "Discovered via" is where we found the broker. "Search visible" means a listing shows in web search, no account needed. Unknown means untested, not hidden.

<div id="all-brokers">
<label>Search: <input type="text" id="q" placeholder="Broker, website, source, or category" oninput="resetPage()"></label>
<label>Coverage:
<select id="cov" onchange="resetPage()"><option value="">All</option><option value="scored">Scored</option><option value="not yet tested">Not yet tested</option></select>
</label>
<label>Search visible:
<select id="sv" onchange="resetPage()"><option value="">All</option><option value="yes">Yes</option><option value="no">No</option><option value="unknown">Unknown</option></select>
</label>
<p id="count"></p>
<p id="pager"></p>
<div style="overflow-x:auto">
<table id="all-table">
<thead><tr><th>Broker</th><th>Grade</th><th>Website</th><th>Discovered via</th><th>Category</th><th>Opt-out method</th><th>Email</th><th>Form</th><th>Phone</th><th>Mail</th><th>Account</th><th>Email scope</th><th>Search visible</th><th>Coverage</th><th>Why not scored / next step</th></tr></thead>
<tbody id="all-body"></tbody>
</table>
</div>
<p id="pager2"></p>
<noscript><p>Enable JavaScript to search. Full data: _data/brokers.yaml.</p></noscript>
</div>

## FAQ

**Why did you make this?** Opting out took weeks for one family. No public list graded the exit. We built the list we needed.

**Why should I care?** Brokers sell your address, age, and relatives. Search engines surface many listings free. Anyone can find you.

**How can I help?** Add a broker. Add opt-out evidence. Test one unscored broker. See [contributing](CONTRIBUTING.md).

**Why only 40 scored?** A grade needs a real opt-out run. Forty runs are done. The rest wait for pilots.

**Does unscored mean safe?** No. Unscored means untested. Treat every broker as holding your data.

**How do I opt out?** Use the opt-out method in the table. Start with search-visible brokers. Keep proof of each request.

**What should government do?** Pass one-request deletion law. California and Nebraska bills show the model. One request should bind every broker. [Bring it to your state](law.md): sample email, testimony tips, and law trackers.

Data: [brokers.yaml](_data/brokers.yaml). JSON and CSV files are generated views. Do not edit them.
