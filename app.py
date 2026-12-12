from pathlib import Path
import json, html, urllib.parse
import streamlit as st
ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'data.json').read_text(encoding='utf-8'))
S={s['id']:s for s in D['sections']}
T=D['tours']
def asset(key): return ROOT/D['assets'][key]['path']
def wa(message): return 'https://wa.me/919494244019?text='+urllib.parse.quote(message)
def anchor(name): st.markdown(f'<div id="{name}"></div>',unsafe_allow_html=True)
st.set_page_config(page_title='Yogi Tours | Journey Within. Journey Beyond.',page_icon='🌿',layout='wide')
st.markdown('<style>'+ (ROOT/'style.css').read_text()+'</style>',unsafe_allow_html=True)
a,b=st.columns([1,5]); a.image(str(ROOT/'assets/logo.png'),width=180)
b.markdown('<nav><a href="#home">Home</a><a href="#tours">Upcoming Tours</a><a href="#philosophy">Our Philosophy</a><a href="#about">About Us</a><a href="#faq">FAQs</a><a href="#contact">Contact</a></nav>',unsafe_allow_html=True)
anchor('home')
st.markdown('''<div class="hero"><div class="eyebrow">SPIRITUAL TOURS &amp; TREKKINGS · 15 YEARS OF EXPERIENCE</div><h1>Explore the World.<br>Discover Yourself.</h1><p>Sacred journeys, meditation, nature and conscious living — with Yogi Tours.</p><a class="gold" href="#tours">Explore Upcoming Journeys</a><a class="outline" href="#contact">Talk to Our Team</a><div class="tagline">Journey Within. Journey Beyond.</div></div>''',unsafe_allow_html=True)
for col,item in zip(st.columns(4),S['trust']['items']): col.markdown(f'<div class="trust">{html.escape(item)}</div>',unsafe_allow_html=True)
anchor('tours'); st.header('Upcoming Journeys 2027'); st.caption('Choose a meaningful journey. Contact our team to confirm availability.')
for col,t in zip(st.columns(3),T):
 with col:
  with st.container(border=True):
   st.image(str(asset(t['poster']) if 'poster' in t else ROOT/'assets/gujarat-cover.png'),use_container_width=True)
   st.subheader(t['title']); st.write(t['dateLabel']); st.caption(f"{t['days']} days / {t['nights']} nights · {t['route']}")
   st.markdown(f"### ₹{t['priceINR']:,} / person"); st.write(t['description'])
   st.link_button('Enquire on WhatsApp',t['enquiryUrl'],use_container_width=True)
   with st.expander('Highlights & tour details'):
    st.write(' • '.join(t['highlights']))
    for i,day in enumerate(t.get('itinerary',[]),1): st.write(f'**Day {i}:** {day}')
    for k in ('includes','excludes'):
     if k in t: st.write('**'+k.title()+'**'); st.write('\n'.join('- '+x for x in t[k]))
    st.caption(t['notes'])
   if 'brochure' in t: st.download_button('Download PDF brochure',asset(t['brochure']).read_bytes(),file_name=asset(t['brochure']).name,mime='application/pdf',key=t['id'])
   if 'website' in t: st.link_button('Visit festival website',t['website'])
anchor('philosophy'); st.header(S['philosophy']['headline']); st.write(S['philosophy']['body']); st.caption('All age groups are welcome to enquire; confirm individual activity and mobility suitability with the team.')
st.header(S['experiences']['headline'])
for col,item in zip(st.columns(3)*2,S['experiences']['items']): col.markdown(f'<div class="trust">✦ {html.escape(item)}</div>',unsafe_allow_html=True)
st.header('Ultimate Health Festival'); a,b=st.columns([1,2]); a.image(str(asset('healthPoster')),use_container_width=True)
with b:
 st.write(S['wellness']['body']); st.write('15–20 February 2027 · Araku Hills, Aranya Resorts'); st.write('Meditation, yoga, nutrition, dance, bhajan, satsang and other advertised wellness activities.'); st.caption(T[1]['notes']); st.link_button('Explore the festival','https://uhfest.com/')
anchor('about'); st.header(S['about']['headline']); st.write(S['about']['body'])
for col,p in zip(st.columns(2),D['partners']):
 with col:
  st.image(str(asset(p['portrait'])),width=280); st.subheader(p['name']); st.write(p['role']); st.markdown(f"[☎ {p['displayPhone']}](tel:{p['phone']})"); st.link_button('WhatsApp '+p['name'],p['whatsapp'])
st.header('Tour posters & brochures'); st.caption('Promotional visuals; Gujarat brochure contains AI-generated illustrations.')
for col,t in zip(st.columns(3),T): col.image(str(asset(t['poster']) if 'poster' in t else ROOT/'assets/gujarat-cover.png'),caption=t['title'],use_container_width=True)
anchor('faq'); st.header('Frequently Asked Questions')
for f in S['faq']['items']:
 with st.expander(f['q']): st.write(f['a'])
anchor('contact'); st.header('Begin Your Spiritual Journey')
with st.form('enquiry'):
 name=st.text_input('Full name'); phone=st.text_input('Mobile / WhatsApp number'); tour=st.selectbox('Select tour',[t['title'] for t in T]); count=st.number_input('Number of travellers',min_value=1,max_value=100,value=1); message=st.text_area('Special requirements (optional)'); consent=st.checkbox('I agree to share these details with Yogi Tours via WhatsApp.'); submit=st.form_submit_button('Prepare WhatsApp enquiry')
if submit:
 if not name.strip() or not phone.strip() or not consent: st.error('Enter your name, phone number and consent.')
 else: st.link_button('Open WhatsApp and send enquiry',wa(f'Namaste Yogi Tours!\nName: {name}\nPhone: {phone}\nTour: {tour}\nTravellers: {count}\nMessage: {message}')); st.info('Your booking is not confirmed until the organiser responds.')
st.divider(); st.write('**YOGI TOURS** · Journey Within. Journey Beyond.'); st.caption(D['project']['legalName']+' · LLP registration: '+D['project']['registration']); st.markdown('[Email: pyramythri@gmail.com](mailto:pyramythri@gmail.com) · [Festival website](https://uhfest.com/)'); st.caption('Privacy: this app does not save enquiry details to a database. WhatsApp receives details only when you choose to send them. Confirm written booking and cancellation terms before payment.')
st.markdown('<a class="floatcall" href="tel:+917965861331" title="Call AI Voice Agent">☎</a>',unsafe_allow_html=True)
st.markdown('[☎ AI Voice Agent: +91 7965861331](tel:+917965861331)')
with st.sidebar:
 st.header('💬 Yogi Tours Assistant'); st.caption('Local tour and FAQ assistant — not a live AI service.')
 question=st.selectbox('How can we help?',['Choose a question']+[f['q'] for f in S['faq']['items']]+[t['title'] for t in T]);
 for f in S['faq']['items']:
  if question==f['q']: st.info(f['a'])
 for t in T:
  if question==t['title']: st.info(f"{t['dateLabel']} · ₹{t['priceINR']:,} per person · {t['route']}. Contact the team for availability.")
 st.link_button('Chat with our team on WhatsApp',wa('Namaste! I have a question about Yogi Tours.')); st.markdown('[☎ Call AI Voice Agent](tel:+917965861331)')
