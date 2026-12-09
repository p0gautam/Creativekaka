const PUBLIC_KEY = "sb_publishable_bM0qk32xZVWCB6qsCcQ9yw_HIFHhAxS";
const origins = new Set(["https://creativekaka.com","https://www.creativekaka.com","http://localhost:3001","http://127.0.0.1:3001"]);
const url = Deno.env.get("SUPABASE_URL")!;
const secret = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const dbHeaders = {"apikey":secret,"Authorization":"Bearer "+secret,"Content-Type":"application/json"};
Deno.serve(async req => {
 const origin=req.headers.get("origin")||"";
 const headers={"Content-Type":"application/json","Access-Control-Allow-Origin":origins.has(origin)?origin:"https://creativekaka.com","Vary":"Origin","Access-Control-Allow-Headers":"apikey, content-type","Access-Control-Allow-Methods":"POST, OPTIONS"};
 const reply=(status:number,body:unknown)=>new Response(JSON.stringify(body),{status,headers});
 if(!origins.has(origin))return reply(403,{error:"Origin not allowed"});
 if(req.method==="OPTIONS")return new Response(null,{status:204,headers});
 if(req.method!=="POST")return reply(405,{error:"Method not allowed"});
 // Publishable application key identifies the website, not an individual user.
 // Database access remains service-only; no public read/insert privileges.
 if(req.headers.get("apikey")!==PUBLIC_KEY)return reply(401,{error:"Invalid application key"});
 try{
  const reader=req.body?.getReader();if(!reader)return reply(400,{error:"Missing body"});
  let text="",size=0;const decoder=new TextDecoder();
  while(true){const {value,done}=await reader.read();if(done)break;size+=value.byteLength;if(size>16000){await reader.cancel();return reply(413,{error:"Request too large"});}text+=decoder.decode(value,{stream:true});}
  text+=decoder.decode();let b;try{b=JSON.parse(text);}catch{return reply(400,{error:"Invalid JSON"});}
  const clean=(v:unknown,max:number,required=false)=>{if(typeof v!=="string"||v.trim().length>max||(required&&!v.trim()))throw new Error("validation");return v.trim();};
  if(b.website)return reply(400,{error:"Unable to submit"});
  const id=clean(b.id,36,true);if(!/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(id))throw new Error("validation");
  const phone=clean(b.phone,22,true).replace(/\D/g,"");if(!/^\d{10,15}$/.test(phone))throw new Error("validation");
  const page=clean(b.page,100,true);const services:Record<string,string>={"/":"marketing for my business","/travel":"travel marketing","/real-estate":"real estate marketing","/media-production":"media production"};
  if(!services[page])throw new Error("validation");
  const pick=(obj:unknown,keys:string[],max:number)=>{const out:Record<string,string>={};if(obj&&typeof obj==="object"&&!Array.isArray(obj))for(const k of keys){const v=(obj as Record<string,unknown>)[k];if(v!==undefined)out[k]=clean(v,max);}return out;};
  const details=pick(b.details,["biz_type","ad_budget","leads_day","decision","production_type","timeline","prod_budget"],300);
  const attribution=pick(b.attribution,["utm_source","utm_medium","utm_campaign","utm_content","gclid","fbclid"],500);
  const row={id,name:clean(b.name,160,true),phone,company:clean(b.company||"",160),message:clean(b.message,2500,true),service:services[page],page,details,attribution,privacy_version:"2026-12-09"};
  if(details.ad_budget?.includes("Below")||details.biz_type==="Other")return reply(422,{error:"Please review the service eligibility requirements."});
  // A salted hash limits repeat submissions without storing the raw network address.
  const ip=req.headers.get("x-forwarded-for")?.split(",")[0].trim()||"unknown";
  const bytes=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(secret+":"+ip));
  const bucket=Array.from(new Uint8Array(bytes),x=>x.toString(16).padStart(2,"0")).join("");
  const limit=await fetch(url+"/rest/v1/rpc/consume_enquiry_limit",{method:"POST",headers:dbHeaders,body:JSON.stringify({p_bucket:bucket})});
  if(!limit.ok)return reply(503,{error:"Please try again shortly"});
  if(await limit.json()!==true)return reply(429,{error:"Too many enquiries. Please wait ten minutes or contact us on WhatsApp."});
  const result=await fetch(url+"/rest/v1/enquiries?on_conflict=id",{method:"POST",headers:{...dbHeaders,Prefer:"resolution=ignore-duplicates,return=minimal"},body:JSON.stringify(row)});
  if(!result.ok)return reply(503,{error:"We could not save your enquiry. Please try again."});
  return reply(200,{success:true,id});
 }catch(error){return reply(error instanceof Error&&error.message==="validation"?400:500,{error:"Please check your details and try again."});}
});
