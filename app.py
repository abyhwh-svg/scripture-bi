from view_only import disable_player_download, view_chart
from pathlib import Path
import re
from html import escape as _escape_ui
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Scripture", page_icon="🌍", layout="wide")
# Streamlit may preserve Python imports after updating the repository.
import importlib as _locale_importlib
import network_language_names as _language_names
import network_language as _network_language
from hashlib import sha256 as _locale_sha256
from pathlib import Path as _LocalePath

# Refresh the cached language modules once per source revision, not just when a
# particular language was first introduced. Streamlit reruns preserve imports.
_locale_revision = tuple(
    _locale_sha256(_LocalePath(module.__file__).read_bytes()).hexdigest()
    for module in (_language_names, _network_language)
)
if getattr(_network_language, "_loaded_source_revision", None) != _locale_revision:
    _locale_importlib.invalidate_caches()
    _language_names = _locale_importlib.reload(_language_names)
    _network_language = _locale_importlib.reload(_network_language)
    _network_language._loaded_source_revision = _locale_revision

def _merge_locale_display_terms(locale, terms):
    """Prefer contextual translations without replacing a translation with English."""
    target = _network_language.TRANSLATIONS[locale]
    for key, value in terms.items():
        english = _network_language.TRANSLATIONS["en"].get(key, key)
        if locale == "en" or value not in (key, english) or target.get(key, key) in (key, english):
            target[key] = value
# Display-only atlas vocabulary. Underlying book names, dates, references, places and IDs stay unchanged.
_ATLAS_UI = {"en":{"An interactive historical atlas":"An interactive historical atlas","Click the globe to discover the geographical and historical world of the Bible.":"Click the globe to discover the geographical and historical world of the Bible.","Enter Scripture atlas":"Enter Scripture atlas","Atlas":"Atlas","Old Testament":"Old Testament","New Testament":"New Testament","Bible books":"Bible books","Mapped places":"Mapped places","Event records":"Event records","Research mode":"Research mode","Globe":"Globe","World map":"World map","Eastern Mediterranean (overview)":"Eastern Mediterranean (overview)","Context and authorship":"Context and authorship","Religious traditions":"Religious traditions","Kingdoms and royal history":"Kingdoms and royal history","Messianic lineage and people":"Messianic lineage and people","Comparative canon":"Comparative canon","Follow globe focus":"Follow globe focus","All regions":"All regions","All linked topics":"All linked topics","Hebrew Scriptures":"Hebrew Scriptures","Greek Scriptures":"Greek Scriptures","Recorded events":"Recorded events","Year (negative = BCE; positive = CE)":"Year (negative = BCE; positive = CE)","Year (BCE / CE)":"Year (BCE / CE)","Time covered":"Time covered","Writer":"Writer","Writing location":"Writing location","Event location":"Event location","Selected focus":"Selected focus","Featured evidence":"Featured evidence","No event records for the current selection.":"No event records for the current selection.","When":"When","What happened":"What happened","Location confidence":"Location confidence","Completed":"Completed","Written":"Written","listed writer labels":"listed writer labels","matching archaeological records":"matching archaeological records"},"hy":{"An interactive historical atlas":"Ինտերակտիվ պատմական ատլաս","Click the globe to discover the geographical and historical world of the Bible.":"Սեղմեք գլոբուսի վրա՝ բացահայտելու Աստվածաշնչի աշխարհագրական և պատմական աշխարհը։","Enter Scripture atlas":"Մուտք գործել Սուրբ Գրքի ատլաս","Atlas":"Ատլաս","Old Testament":"Հին Կտակարան","New Testament":"Նոր Կտակարան","Bible books":"Աստվածաշնչի գրքեր","Mapped places":"Քարտեզագրված վայրեր","Event records":"Իրադարձությունների գրառումներ","Research mode":"Հետազոտական ռեժիմ","Globe":"Գլոբուս","World map":"Աշխարհի քարտեզ","Eastern Mediterranean (overview)":"Արևելյան Միջերկրական (ակնարկ)","Context and authorship":"Համատեքստ և հեղինակություն","Religious traditions":"Կրոնական ավանդույթներ","Kingdoms and royal history":"Թագավորություններ և արքայական պատմություն","Messianic lineage and people":"Մեսիական տոհմագիծ և անձինք","Comparative canon":"Կանոնների համեմատություն","Follow globe focus":"Հետևել գլոբուսի ընտրված վայրին","All regions":"Բոլոր տարածաշրջանները","All linked topics":"Բոլոր կապակցված թեմաները","Hebrew Scriptures":"Եբրայերեն Գրություններ","Greek Scriptures":"Հունարեն Գրություններ","Recorded events":"Գրանցված իրադարձություններ","Year (negative = BCE; positive = CE)":"Տարի (բացասական՝ մ.թ.ա., դրական՝ մ.թ.)","Year (BCE / CE)":"Տարի (մ.թ.ա. / մ.թ.)","Time covered":"Ընդգրկված ժամանակաշրջան","Writer":"Հեղինակ","Writing location":"Գրության վայր","Event location":"Իրադարձության վայր","Selected focus":"Ընտրված վայր","Featured evidence":"Առանձնացված ապացույցներ","No event records for the current selection.":"Ընթացիկ ընտրության համար իրադարձությունների գրառումներ չկան։","When":"Երբ","What happened":"Ինչ տեղի ունեցավ","Location confidence":"Վայրի որոշման վստահելիություն","Completed":"Ավարտվել է","Written":"Գրվել է","listed writer labels":"նշված հեղինակների անուններ","matching archaeological records":"համապատասխան հնագիտական գրառումներ"},"he":{"An interactive historical atlas":"אטלס היסטורי אינטראקטיבי","Click the globe to discover the geographical and historical world of the Bible.":"לחצו על הגלובוס כדי לגלות את העולם הגאוגרפי וההיסטורי של המקרא.","Enter Scripture atlas":"כניסה לאטלס כתבי הקודש","Atlas":"אטלס","Old Testament":"הברית הישנה","New Testament":"הברית החדשה","Bible books":"ספרי המקרא","Mapped places":"מקומות ממופים","Event records":"רשומות אירועים","Research mode":"מצב מחקר","Globe":"גלובוס","World map":"מפת העולם","Eastern Mediterranean (overview)":"מזרח הים התיכון (סקירה)","Context and authorship":"הקשר וזהות המחברים","Religious traditions":"מסורות דתיות","Kingdoms and royal history":"ממלכות והיסטוריה מלכותית","Messianic lineage and people":"שושלת המשיח ואישים","Comparative canon":"השוואת קאנונים","Follow globe focus":"מעקב אחר המיקום בגלובוס","All regions":"כל האזורים","All linked topics":"כל הנושאים המקושרים","Hebrew Scriptures":"כתבי הקודש העבריים","Greek Scriptures":"כתבי הקודש היווניים","Recorded events":"אירועים מתועדים","Year (negative = BCE; positive = CE)":"שנה (שלילי = לפנה״ס; חיובי = לספירה)","Year (BCE / CE)":"שנה (לפנה״ס / לספירה)","Time covered":"התקופה המתוארת","Writer":"כותב","Writing location":"מקום הכתיבה","Event location":"מקום האירוע","Selected focus":"מיקום נבחר","Featured evidence":"ראיות נבחרות","No event records for the current selection.":"אין רשומות אירועים לבחירה הנוכחית.","When":"מתי","What happened":"מה קרה","Location confidence":"רמת ודאות לגבי המיקום","Completed":"הושלם","Written":"נכתב","listed writer labels":"שמות כותבים רשומים","matching archaeological records":"רשומות ארכאולוגיות תואמות"},"ar":{"An interactive historical atlas":"أطلس تاريخي تفاعلي","Click the globe to discover the geographical and historical world of the Bible.":"انقر على الكرة الأرضية لاكتشاف العالم الجغرافي والتاريخي للكتاب المقدس.","Enter Scripture atlas":"الدخول إلى أطلس الكتاب المقدس","Atlas":"الأطلس","Old Testament":"العهد القديم","New Testament":"العهد الجديد","Bible books":"أسفار الكتاب المقدس","Mapped places":"المواقع المحددة على الخريطة","Event records":"سجلات الأحداث","Research mode":"وضع البحث","Globe":"الكرة الأرضية","World map":"خريطة العالم","Eastern Mediterranean (overview)":"شرق البحر المتوسط (نظرة عامة)","Context and authorship":"السياق وهوية المؤلفين","Religious traditions":"التقاليد الدينية","Kingdoms and royal history":"الممالك والتاريخ الملكي","Messianic lineage and people":"نسب المسيح والشخصيات","Comparative canon":"مقارنة قوائم الأسفار القانونية","Follow globe focus":"متابعة الموقع المحدد على الكرة الأرضية","All regions":"جميع المناطق","All linked topics":"جميع المواضيع المرتبطة","Hebrew Scriptures":"الأسفار العبرانية","Greek Scriptures":"الأسفار اليونانية","Recorded events":"الأحداث المسجلة","Year (negative = BCE; positive = CE)":"السنة (سالب = قبل الميلاد؛ موجب = ميلادي)","Year (BCE / CE)":"السنة (قبل الميلاد / ميلادي)","Time covered":"الفترة الزمنية المشمولة","Writer":"الكاتب","Writing location":"مكان الكتابة","Event location":"مكان الحدث","Selected focus":"الموقع المحدد","Featured evidence":"الأدلة المختارة","No event records for the current selection.":"لا توجد سجلات أحداث للاختيار الحالي.","When":"متى","What happened":"ما الذي حدث","Location confidence":"مدى الثقة في تحديد الموقع","Completed":"اكتمل","Written":"كُتب","listed writer labels":"أسماء الكتّاب المدرجة","matching archaeological records":"السجلات الأثرية المطابقة"},"es":{"An interactive historical atlas":"Un atlas histórico interactivo","Click the globe to discover the geographical and historical world of the Bible.":"Haz clic en el globo para descubrir el mundo geográfico e histórico de la Biblia.","Enter Scripture atlas":"Entrar en el atlas de las Escrituras","Atlas":"Atlas","Old Testament":"Antiguo Testamento","New Testament":"Nuevo Testamento","Bible books":"Libros de la Biblia","Mapped places":"Lugares cartografiados","Event records":"Registros de acontecimientos","Research mode":"Modo de investigación","Globe":"Globo","World map":"Mapa del mundo"},"fr":{"An interactive historical atlas":"Un atlas historique interactif","Click the globe to discover the geographical and historical world of the Bible.":"Cliquez sur le globe pour découvrir le monde géographique et historique de la Bible.","Enter Scripture atlas":"Accéder à l’atlas des Écritures","Atlas":"Atlas","Old Testament":"Ancien Testament","New Testament":"Nouveau Testament","Bible books":"Livres de la Bible","Mapped places":"Lieux cartographiés","Event records":"Événements recensés","Research mode":"Mode recherche","Globe":"Globe","World map":"Carte du monde"},"de":{"An interactive historical atlas":"Ein interaktiver historischer Atlas","Click the globe to discover the geographical and historical world of the Bible.":"Klicken Sie auf den Globus, um die geografische und historische Welt der Bibel zu entdecken.","Enter Scripture atlas":"Schriftatlas öffnen","Atlas":"Atlas","Old Testament":"Altes Testament","New Testament":"Neues Testament","Bible books":"Bücher der Bibel","Mapped places":"Kartierte Orte","Event records":"Ereigniseinträge","Research mode":"Forschungsmodus","Globe":"Globus","World map":"Weltkarte"},"pt":{"An interactive historical atlas":"Um atlas histórico interativo","Click the globe to discover the geographical and historical world of the Bible.":"Clique no globo para descobrir o mundo geográfico e histórico da Bíblia.","Enter Scripture atlas":"Entrar no atlas das Escrituras","Atlas":"Atlas","Old Testament":"Antigo Testamento","New Testament":"Novo Testamento","Bible books":"Livros da Bíblia","Mapped places":"Locais mapeados","Event records":"Registros de eventos","Research mode":"Modo de pesquisa","Globe":"Globo","World map":"Mapa-múndi"},"ru":{"An interactive historical atlas":"Интерактивный исторический атлас","Click the globe to discover the geographical and historical world of the Bible.":"Нажмите на глобус, чтобы открыть географический и исторический мир Библии.","Enter Scripture atlas":"Открыть атлас Священного Писания","Atlas":"Атлас","Old Testament":"Ветхий Завет","New Testament":"Новый Завет","Bible books":"Книги Библии","Mapped places":"Места на карте","Event records":"Записи о событиях","Research mode":"Режим исследования","Globe":"Глобус","World map":"Карта мира"},"ja":{"An interactive historical atlas":"インタラクティブな歴史地図帳","Click the globe to discover the geographical and historical world of the Bible.":"地球儀をクリックして、聖書の地理的・歴史的な世界を探索しましょう。","Enter Scripture atlas":"聖書地図帳に入る","Atlas":"地図帳","Old Testament":"旧約聖書","New Testament":"新約聖書","Bible books":"聖書の書","Mapped places":"地図に表示された場所","Event records":"出来事の記録","Research mode":"研究モード","Globe":"地球儀","World map":"世界地図"},"zh":{"An interactive historical atlas":"互动历史地图集","Click the globe to discover the geographical and historical world of the Bible.":"点击地球仪，探索圣经的地理与历史世界。","Enter Scripture atlas":"进入圣经地图集","Atlas":"地图集","Old Testament":"旧约","New Testament":"新约","Bible books":"圣经书卷","Mapped places":"已标注地点","Event records":"事件记录","Research mode":"研究模式","Globe":"地球仪","World map":"世界地图"},"zh-Hant":{"An interactive historical atlas":"互動歷史地圖集","Click the globe to discover the geographical and historical world of the Bible.":"點擊地球儀，探索聖經的地理與歷史世界。","Enter Scripture atlas":"進入聖經地圖集","Atlas":"地圖集","Old Testament":"舊約","New Testament":"新約","Bible books":"聖經書卷","Mapped places":"已標註地點","Event records":"事件紀錄","Research mode":"研究模式","Globe":"地球儀","World map":"世界地圖"},"ko":{"An interactive historical atlas":"대화형 역사 지도","Click the globe to discover the geographical and historical world of the Bible.":"지구본을 클릭하여 성경의 지리적·역사적 세계를 탐험하세요.","Enter Scripture atlas":"성경 지도 들어가기","Atlas":"지도","Old Testament":"구약 성경","New Testament":"신약 성경","Bible books":"성경의 책","Mapped places":"지도에 표시된 장소","Event records":"사건 기록","Research mode":"연구 모드","Globe":"지구본","World map":"세계 지도"},"hi":{"An interactive historical atlas":"एक इंटरैक्टिव ऐतिहासिक एटलस","Click the globe to discover the geographical and historical world of the Bible.":"बाइबल के भौगोलिक और ऐतिहासिक संसार का पता लगाने के लिए ग्लोब पर क्लिक करें।","Enter Scripture atlas":"पवित्र शास्त्र के एटलस में प्रवेश करें","Atlas":"एटलस","Old Testament":"पुराना नियम","New Testament":"नया नियम","Bible books":"बाइबल की पुस्तकें","Mapped places":"मानचित्र पर चिह्नित स्थान","Event records":"घटनाओं के रिकॉर्ड","Research mode":"शोध मोड","Globe":"ग्लोब","World map":"विश्व मानचित्र"},"it":{"An interactive historical atlas":"Un atlante storico interattivo","Click the globe to discover the geographical and historical world of the Bible.":"Fai clic sul globo per scoprire il mondo geografico e storico della Bibbia.","Enter Scripture atlas":"Entra nell’atlante delle Scritture","Atlas":"Atlante","Old Testament":"Antico Testamento","New Testament":"Nuovo Testamento","Bible books":"Libri della Bibbia","Mapped places":"Luoghi mappati","Event records":"Registri degli eventi","Research mode":"Modalità ricerca","Globe":"Globo","World map":"Mappa del mondo"},"fa":{"An interactive historical atlas":"اطلس تاریخی تعاملی","Click the globe to discover the geographical and historical world of the Bible.":"روی کرهٔ زمین کلیک کنید تا جهان جغرافیایی و تاریخی کتاب مقدس را کشف کنید.","Enter Scripture atlas":"ورود به اطلس کتاب مقدس","Atlas":"اطلس","Old Testament":"عهد عتیق","New Testament":"عهد جدید","Bible books":"کتاب‌های کتاب مقدس","Mapped places":"مکان‌های روی نقشه","Event records":"سوابق رویدادها","Research mode":"حالت پژوهش","Globe":"کرهٔ زمین","World map":"نقشهٔ جهان"}}
for _locale, _labels in _ATLAS_UI.items():
    _merge_locale_display_terms(_locale, _labels)
from scripture_ui_locale import register as _register_scripture_ui
_register_scripture_ui(_network_language.TRANSLATIONS)
t = _network_language.language_menu()
st.link_button(t("Open Motherboard"), _network_language.language_url("https://intergalactic-motherboard.onrender.com/"))

st.markdown("""<style>
.stApp {background: radial-gradient(ellipse at top, #203c50, #0a1725 75%); color: #eef2f5;}
[data-testid="stHeader"] {background: #0a1725;}
h1,h2,h3 {color: #e8c98d !important;}
[data-testid="stMetric"] {background: #172e40; border: 1px solid #385062; border-radius: 10px; padding: 12px;}
[data-testid="stCaptionContainer"] {color: #bacbd8;}
a {color: #91d5ef !important;}
.st-key-timeline_mobile {display:none;}
@media (max-width:700px) {
[data-testid="stHorizontalBlock"] {flex-wrap:wrap!important;}
[data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {flex:1 1 100%!important;width:100%!important;min-width:0!important;}
.st-key-atlas_top_nav [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {flex:1 1 calc(50% - .5rem)!important;width:calc(50% - .5rem)!important;min-width:0!important;}
.st-key-timeline_desktop {display:none!important;}
.st-key-timeline_mobile {display:block!important;}
}
</style>""", unsafe_allow_html=True)


from globe import globe
if "atlas_open" not in st.session_state:
    babylon_archive = st.query_params.get("archaeology") == "babylon"
    st.session_state.atlas_open = babylon_archive
    if babylon_archive:
        st.session_state.atlas_page = "Archaeology"
if not st.session_state.atlas_open:
    import base64
    cave = base64.b64encode((ROOT / "welcome_cavern.jpg").read_bytes()).decode()
    st.markdown(f"""<style>
    .stApp {{background: #090807 url('data:image/jpeg;base64,{cave}') center center / cover fixed no-repeat;}}
    [data-testid="stHeader"] {{background:transparent;}}
    [data-testid="stMainBlockContainer"] {{padding-top:1.2rem;padding-bottom:1rem;}}
    [data-testid="stBaseButton-primary"] {{background:linear-gradient(110deg,#b29259,#e1c58c,#b29259);color:#211a10;border:1px solid #dfc48e;box-shadow:0 0 20px #b2925930;}}
    .welcome-topics {{display:flex;justify-content:center;gap:clamp(12px,5vw,70px);color:#e8c98d;flex-wrap:wrap;text-align:center;font-size:clamp(1rem,2vw,1.35rem);}}
    .welcome-topics svg {{display:block;margin:0 auto 5px;width:32px;height:32px;fill:none;stroke:currentColor;stroke-width:1.5;}}
    </style>""", unsafe_allow_html=True)
    st.markdown(f'<div dir="auto" style="text-align:center;color:#c8b58e">{_escape_ui(t("An interactive historical atlas"))}</div><h1 dir="auto" style="text-align:center;font-size:clamp(2rem,6vw,4rem)">{_escape_ui(t("Scripture"))}</h1>', unsafe_allow_html=True)
    import streamlit.components.v1 as components
    entrance = components.declare_component("scripture_entrance", path=str(ROOT / "entrance_component"))
    if entrance(config={"lon":34}, label=t("Enter Scripture atlas"), locale=st.query_params.get("lang","en"), texture=base64.b64encode((ROOT / "earth_texture.jpg").read_bytes()).decode(), key="welcome_entrance_"+str(st.session_state.get("entrance_generation",0)), default=False):
        st.session_state.atlas_open = True
        st.rerun()
    st.markdown(f'<p dir="auto" style="text-align:center;color:#e4cca0">{_escape_ui(t("Click the globe to discover the geographical and historical world of the Bible."))}</p>', unsafe_allow_html=True)
    st.markdown(f'''<div class="welcome-topics" dir="auto"><span><svg viewBox="0 0 24 24"><path d="M12 5Q6 2 2 5v15q5-3 10 0 5-3 10 0V5q-5-3-10 0v15"/></svg>{_escape_ui(t("Scripture"))}</span><span><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="5" ry="10"/><path d="M2 12h20M5 6h14M5 18h14"/></svg>{_escape_ui(t("Geography"))}</span><span><svg viewBox="0 0 24 24"><path d="M2 8l10-6 10 6H2zm2 12h16M2 22h20M6 9v10m6-10v10m6-10v10"/></svg>{_escape_ui(t("Archaeology"))}</span></div>''', unsafe_allow_html=True)
    st.stop()

if st.button(t("← Home"), key="atlas_home"):
    # The entrance globe is for first arrival, not the in-app Home destination.
    st.session_state.atlas_open = True
    st.session_state.atlas_page = "Atlas"
    if "archaeology" in st.query_params:
        del st.query_params["archaeology"]
    st.rerun()

@st.cache_data
def load():
    books = pd.read_csv(ROOT / "bible_books_combined.csv", encoding="utf-8-sig").fillna("")
    places = pd.read_csv(ROOT / "places.csv").fillna("")
    events = pd.read_csv(ROOT / "events.csv").fillna("")
    return books, places, events

books, places, events = load()
places_by_id = places.set_index("place_id")

def find_writing_place(raw):
    s = str(raw).lower()
    # Approximate location resolution; do not geocode broad regions as exact sites.
    rules = [
        ("plains of moab", "moab"), ("shushan", "shushan"),
        ("syrian antioch", "antioch"), ("caesarea", "caesarea"),
        ("jerusalem", "jerusalem"), ("near jerusalem", "jerusalem"),
        ("ephesus", "ephesus"), ("corinth", "corinth"),
        ("patmos", "patmos"), ("rome", "rome"),
        ("babylon", "babylon"), ("macedonia", "macedonia"),
        ("samaria", "samaria"), ("egypt", "egypt"),
        ("judah", "judah"), ("israel", "israel"),
        ("canaan", "canaan"),
    ]
    for label, key in rules:
        if label in s:
            return key
    return ""  # Wilderness/unknown location: don't invent a precise point.

books["writer_place_id"] = books["Place Written"].map(find_writing_place)
books["testament"] = books["Scripture Division"].map({"Hebrew Scriptures":"Old Testament / Hebrew Scriptures", "Greek Scriptures":"New Testament / Greek Scriptures"})

st.title(t("Scripture"))
st.caption(t("Explore scripture, geography and physical evidence • approximate historical coordinates"))
def _refresh_atlas_study(name, data_paths):
    """Refresh cached study data on an actual source revision."""
    _locale_importlib.invalidate_caches()
    module = _locale_importlib.import_module(name)
    revision = tuple(
        _locale_sha256(path.read_bytes()).hexdigest()
        for path in (Path(module.__file__), *(ROOT / p for p in data_paths))
    )
    if getattr(module, "_loaded_source_revision", None) != revision:
        module = _locale_importlib.reload(module)
        module._loaded_source_revision = revision
    return module

_refresh_atlas_study("hellenistic_timeline",
                     ("hellenistic_writings.json", "hellenistic_translations.json"))
_refresh_atlas_study("bible_message_timeline",
                     ("bible_message_milestones.json", "bible_message_translations.json"))
from bible_message_timeline import timeline_panel, translator as timeline_translate
from health_study import navigation_label as health_navigation_label
health_locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
areas = ["Human Health", "Book study", "Context and authorship", "Religious traditions", "Kingdoms and royal history", "Messianic lineage and people", "Comparative canon", "Prophecy", "Bible writers", "Historical sources", "Archaeology", "Human Start"]
page = st.session_state.get("atlas_page","Atlas")
navigation = [
    ("Human Health", "Human Health"),
    ("BIBLE PROPHECY", "Prophecy"),
    ("ARCHAEOLOGY", "Archaeology"),
    ("ADDITIONAL WRITINGS", "Comparative canon"),
    ("HUMAN START", "Human Start"),
]
# Scoped to the five top-level research buttons; keep the site's gold accents elsewhere.
from atlas_navigation_style import NAV_CSS
st.markdown(NAV_CSS, unsafe_allow_html=True)
with st.container(key="atlas_top_nav"):
    for col, (label, target) in zip(st.columns(len(navigation)), navigation):
        if col.button(health_navigation_label(health_locale) if target == "Human Health" else t(label), width="stretch", type="secondary" if page == target else "primary", key="network-nav-"+target):
            st.session_state.atlas_page = target
            st.rerun()
if page != "Atlas":
    if st.button(t("← Return to Bible atlas")):
        st.session_state.atlas_page="Atlas"
        st.rerun()
    current_locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    base_workspace_label = timeline_translate(current_locale, t)
    workspace_label = lambda value: health_navigation_label(current_locale) if value == "Human Health" else base_workspace_label(value)
    if st.session_state.get("atlas_workspace") != page:
        st.session_state["atlas_workspace"] = page
    def _remember_workspace():
        st.session_state.atlas_page = st.session_state["atlas_workspace"]
    workspace = st.selectbox(t("Choose research area"), areas, format_func=workspace_label,
                             key="atlas_workspace", on_change=_remember_workspace)
    if workspace == "Book study":
        from book_study import book_study
        st.header(workspace_label("Book study"))
        book_study(books, key="timeline_book_study", default=st.session_state.get("timeline_target_book", "Genesis"))
    elif workspace == "Archaeology":
        from archaeology import load_evidence, research_panel
        evidence = load_evidence(ROOT)
        from archaeology_photos import photo_archive
        photo_archive()
        research_panel(evidence)
    elif workspace == "Human Health":
        _refresh_atlas_study("health_study", ("health_nav.json", "health_visuals_component/content.json", "health_visuals_component/index.html", "health_hygiene_component/content.json", "health_hygiene_component/index.html", *(str(p.relative_to(ROOT)) for p in sorted((ROOT / "health_locales").glob("*.json")))))
        from health_study import health_panel
        health_panel()
    elif workspace == "Human Start":
        from book_study import book_study
        st.header(t("Human Start"))
        _refresh_atlas_study("human_start_study",
                             ("human_start_study.json", "human_start_translations.json",
                              "human_start_component/spirit-comparison.webp.b64",
                              "human_start_atlas.json", "human_start_atlas_translations.json",
                              "human_start_atlas_component/index.html",
                              "human_start_atlas_component/turkey-region.geojson",
                              "assets/study/eden-rivers.json"))
        from human_start_study import human_start_panel
        human_start_panel()
        st.divider()
        book_study(books, key="study_book", default="Genesis")
    elif workspace == "Context and authorship":
        from context_research import context_panel, authorship_panel
        context_panel()
        authorship_panel()
    elif workspace == "Religious traditions":
        from traditions import traditions_panel
        traditions_panel()
    elif workspace == "Kingdoms and royal history":
        from royal_history import royal_history_panel
        royal_history_panel()
    elif workspace == "Comparative canon":
        from canon import canon_panel
        canon_panel()
    elif workspace == "Prophecy":
        # Streamlit can retain imported modules across repository updates.
        # Refresh the study modules once per source/data revision, as with
        # the language catalog above, without reloading on every interaction.
        _prophecy_modules = (
            ("babylon_captures", ("babylon_captures.json", "babylon_captures_translations.json")),
            ("isaiah_cyrus_study", ("isaiah_cyrus_study.json", "isaiah_cyrus_translations.json",
                                  "assets/study/1914-apostasy-trust-in-scripture.webp.b64")),
            ("prophecy", ()),
        )
        _locale_importlib.invalidate_caches()
        for _module_name, _data_paths in _prophecy_modules:
            _study_module = _locale_importlib.import_module(_module_name)
            _revision = tuple(
                _locale_sha256(path.read_bytes()).hexdigest()
                for path in (Path(_study_module.__file__), *(ROOT / p for p in _data_paths))
            )
            if getattr(_study_module, "_loaded_source_revision", None) != _revision:
                _study_module = _locale_importlib.reload(_study_module)
                _study_module._loaded_source_revision = _revision
        _study_module.prophecy_panel()
    elif workspace == "Bible writers":
        from writers import writers_panel
        writers_panel()
    elif workspace == "Historical sources":
        from historical_sources import historical_sources_panel
        historical_sources_panel()
    else:
        from people_research import people_panel
        people_panel()
    st.stop()
# Text-only introduction; deeper artwork and records stay in the research workspaces.
_refresh_atlas_study("atlas_evidence", ("atlas_evidence_locales.json",))
from atlas_evidence import evidence_panel
evidence_panel()

# Reserve a single responsive group for the two Testaments and central globe.
with st.container(key="atlas_testament_globe"):
    filters, map_panel, insights = st.columns([1.15, 3.2, 1.15], gap="medium")
# Reserve this position before declaring the advanced map controls: the narrative
# timeline is visually immediately below the atlas even though the globe needs
# those controls to calculate its markers.
message_timeline_slot = st.container(key="atlas_message_timeline")
divisions = books["testament"].dropna().unique().tolist()
book_choices, chosen_writers = [], []
for col, division, label in [(filters,"Hebrew Scriptures","Old Testament"),(insights,"Greek Scriptures","New Testament")]:
    subset = books[books["Scripture Division"] == division]
    with col:
        st.subheader(t(label))
        st.caption(f"{len(subset)} {t('Books')}")
        picked = st.multiselect(t("Books"),subset["Book Name"].tolist(),key="books_"+division,format_func=t)
        pool = subset[subset["Book Name"].isin(picked)] if picked else subset
        writers = sorted({w.strip() for raw in pool["Writer(s)"] for w in re.split(r";| and ",str(raw)) if w.strip()})
        st.caption(f"{len(writers)} {t('listed writer labels')}")
        chosen = st.multiselect(t("Writers"),writers,key="writers_"+division)
        if picked or chosen:
            pool = pool[pool["Writer(s)"].apply(lambda x: not chosen or any(w in str(x) for w in chosen))]
            book_choices.extend(pool["Book Name"].tolist())
selected_books = books["Book Name"].tolist()
advanced = st.expander(t("Map and historical layer controls"))
with advanced:
    show_writing = st.checkbox(t("Where books were written"), value=True)
    show_events = st.checkbox(t("Where events occurred"), value=True)
    focus = st.selectbox(t("Focus location"), ["Eastern Mediterranean (overview)"] + places["name"].tolist(), format_func=lambda value: t(value) if value == "Eastern Mediterranean (overview)" else value, key="atlas_focus_location")
    view = st.radio(t("Map view"), ["Globe", "World map"], format_func=t, key="atlas_map_view")
    zoom = st.slider(t("Map zoom"), 0.7, 12.0, 1.0, 0.1)
    if st.button(t("Reset map view")):
        st.session_state["map_reset"] = st.session_state.get("map_reset", 0) + 1

selected = books[books["Book Name"].isin(book_choices or selected_books)].copy()
selected = selected[selected["Writer(s)"].apply(lambda x: not chosen_writers or any(w in str(x) for w in chosen_writers))]
selected_events = events[events["book"].isin(selected["Book Name"])].copy()

if focus == "Eastern Mediterranean (overview)":
    center_lat, center_lon = 32, 34
else:
    row = places[places["name"] == focus].iloc[0]
    center_lat, center_lon = float(row["latitude"]), float(row["longitude"])

from archaeology import load_evidence, filter_evidence, add_evidence_layer, research_panel
arch = load_evidence(ROOT)
with advanced:
    show_arch = st.checkbox(t("Archaeological evidence"), value=True)
    year_min, year_max = int(events.year_sort.min()), int(events.year_sort.max())
    years = st.slider(t("Event years (negative = BCE)"), year_min, year_max, (year_min, year_max))
    selected_events = selected_events[selected_events.year_sort.between(*years)]
    arch_place = st.selectbox(t("Archaeology region"), ["Follow globe focus", "All regions"] + sorted({x for raw in arch.related_places for x in raw.split(";")}), format_func=lambda value: t(value) if value in ("Follow globe focus","All regions") else value, key="atlas_arch_region")
    arch_event = st.selectbox(t("Archaeology event connection"), ["All linked topics"] + selected_events["event_name"].tolist(), format_func=t, key="atlas_arch_event")
focus_arch = focus.split(" (")[0] if arch_place == "Follow globe focus" else arch_place
if focus_arch in ("Eastern Mediterranean", "All regions"): focus_arch = ""
event_ids = selected_events.loc[selected_events.event_name == arch_event, "event_id"].tolist()
arch_filtered = filter_evidence(arch, selected["Book Name"].tolist(), focus_arch, event_ids)
from history import history_controls, history_timeline
with advanced:
    historical_period = st.slider(t("Historical period (BCE / CE)"), -4100, 100, (-4100, 100))
    local_only = st.checkbox(t("Historical records near focus"))
    historical, historical_markers = history_controls(ROOT, divisions, focus, historical_period, center_lat, center_lon, local_only)
fig = go.Figure()
if show_writing:
    plotted = selected[selected["writer_place_id"].isin(places_by_id.index)].copy()
    if not plotted.empty:
        plotted["latitude"] = plotted["writer_place_id"].map(places_by_id["latitude"])
        plotted["longitude"] = plotted["writer_place_id"].map(places_by_id["longitude"])
        plotted["details"] = plotted.apply(lambda r: f"<b>{_escape_ui(t(r['Book Name']))}</b><br>{t('Writers')}: {r['Writer(s)']}<br>{t('Written')}: {r['Place Written']}<br>{t('Completed')}: {r['Writing Completed (BCE/CE by division)']} ({'BCE' if r['Scripture Division']=='Hebrew Scriptures' else 'CE'})", axis=1)
        fig.add_trace(go.Scattergeo(lat=plotted["latitude"], lon=plotted["longitude"], text=plotted["details"], hoverinfo="text", mode="markers", name=t("Writing location"), marker=dict(size=9, color="#3cbbe6", opacity=.8, line=dict(width=1, color="white"))))
if show_events and not selected_events.empty:
    mapped = selected_events[selected_events["place_id"].isin(places_by_id.index)].copy()
    mapped["latitude"] = mapped["place_id"].map(places_by_id["latitude"])
    mapped["longitude"] = mapped["place_id"].map(places_by_id["longitude"])
    mapped["details"] = mapped.apply(lambda r: f"<b>{_escape_ui(t(r['event_name']))}</b><br>{_escape_ui(r['reference'].replace(r['book'], t(r['book']), 1))}<br>{_escape_ui(r['period_label'])}<br>{_escape_ui(t(r['summary']))}", axis=1)
    fig.add_trace(go.Scattergeo(lat=mapped["latitude"], lon=mapped["longitude"], text=mapped["details"], hoverinfo="text", mode="markers", name=t("Event location"), marker=dict(size=12, color="#ef9c3d", opacity=.85, symbol="diamond", line=dict(width=1, color="white"))))
if show_arch:
    add_evidence_layer(fig, arch_filtered)
geo = dict(projection_type="natural earth" if view == "World map" else "orthographic", projection_scale=zoom, showland=True, landcolor="#b2b59a", showocean=True, oceancolor="#143e56", showlakes=True, lakecolor="#143e56", showcountries=True, countrycolor="#738779", showcoastlines=True, coastlinecolor="#83938a", bgcolor="#0a1725", showframe=False)
if view == "Globe":
    geo["projection_rotation"] = dict(lon=center_lon, lat=center_lat)
else:
    geo["center"] = dict(lon=center_lon, lat=center_lat)
fig.update_geos(**geo)
fig.update_layout(height=590, margin=dict(l=0,r=0,t=10,b=10), paper_bgcolor="#0a1725", font_color="#eef2f5", legend=dict(orientation="h", x=0,y=-.02,bgcolor="rgba(0,0,0,0)"), dragmode="pan")
fig.add_trace(go.Scattergeo(lat=[center_lat], lon=[center_lon], mode="markers", marker=dict(symbol="star",size=17,color="#f5ce72"),name=t("Selected focus")))
with map_panel:
    st.subheader(t("Interactive atlas"))
    markers=[]
    for trace in fig.data:
        for i,(la,lo) in enumerate(zip(trace.lat,trace.lon)):
            marker=trace.marker
            txt=trace.text[i] if trace.text is not None else trace.name
            markers.append(dict(lat=float(la),lon=float(lo),color=marker.color if isinstance(marker.color,str) else "#e8c98d",symbol=marker.symbol or "circle",text=re.sub(r"<[^>]+>"," ",str(txt))))
    markers.extend(historical_markers)
    for m in historical_markers:
        fig.add_trace(go.Scattergeo(lat=[m["lat"]],lon=[m["lon"]],text=[m["text"]],mode="markers",marker=dict(color=m["color"],size=10),showlegend=False))
    if view == "Globe":
        globe(points=markers,lat=center_lat,lon=center_lon,zoom=zoom)
    else:
        view_chart(fig, use_container_width=True)
    if view == "Globe":
        st.caption(t("Drag with a mouse or finger to turn the globe. It stays where you leave it. Select Rotate globe to resume spinning. Scroll or use + and − to zoom."))
    st.caption(t("Gold star = selected focus. Hover over markers for details. Coordinates are approximate."))
with message_timeline_slot:
    timeline_panel()

with st.expander(t("More research workspaces")):
    for area in areas:
        if st.button(health_navigation_label(health_locale) if area == "Human Health" else timeline_translate(health_locale, t)(area),key="nav_"+area):
            st.session_state.atlas_page=area
            st.rerun()

a,b,c,d = st.columns(4)
a.metric(t("Bible books"), len(books))
b.metric(t("Mapped places"), len(places))
c.metric(t("Event records"), len(events))
d.metric(t("Research mode"), t("Atlas"))
st.subheader(t("Entire Bible — horizontal chronology"))
from chronology import completion_range
timeline = go.Figure()
for division,label,color in [("Hebrew Scriptures","Hebrew Scriptures","#d4aa52"),("Greek Scriptures","Greek Scriptures","#60a5fa")]:
    points=[]
    for _,r in books[books["Scripture Division"]==division].iterrows():
        bounds=completion_range(r["Writing Completed (BCE/CE by division)"],division=="Hebrew Scriptures")
        if bounds is not None:
            points.append((sum(bounds)/2,r["Book Name"],r["Time Covered"],r["Writer(s)"]))
    timeline.add_trace(go.Scatter(x=[p[0] for p in points],y=[t(label)]*len(points),text=[t(p[1]) for p in points],customdata=[[p[2],p[3]] for p in points],mode="markers",name=t(label),marker=dict(color=color,size=10),hovertemplate="%{text}<br>" + t("Time covered") + ": %{customdata[0]}<br>" + t("Writer") + ": %{customdata[1]}<extra></extra>"))
timeline.add_trace(go.Scatter(x=events.year_sort,y=[t("Recorded events")]*len(events),text=events.event_name.map(t),mode="markers",name=t("Recorded events"),marker=dict(color="#ef9c3d",size=10),hovertemplate="%{text}<extra></extra>"))
timeline.update_layout(height=300,xaxis_title=t("Year (negative = BCE; positive = CE)"),paper_bgcolor="#0a1725",plot_bgcolor="#0a1725",font_color="#eef2f5",legend=dict(orientation="h"),margin=dict(l=10,r=10,t=20,b=40))
with st.container(key="timeline_desktop"):
    view_chart(timeline,use_container_width=True,key="desktop_chronology")
with st.container(key="timeline_mobile"):
    vertical=go.Figure()
    for trace in timeline.data:
        vertical.add_trace(go.Scatter(x=list(trace.y),y=list(trace.x),text=trace.text,customdata=trace.customdata,mode="markers",name=trace.name,marker=trace.marker,hovertemplate=trace.hovertemplate))
    vertical.update_layout(height=720,yaxis=dict(title=t("Year (BCE / CE)"),autorange="reversed"),xaxis=dict(side="top",tickangle=-25),paper_bgcolor="#0a1725",plot_bgcolor="#0a1725",font_color="#eef2f5",showlegend=False,margin=dict(l=45,r=10,t=100,b=20))
    view_chart(vertical,use_container_width=True,key="mobile_chronology")
st.caption(t("All books with parseable completion dates; hover for time covered and writers. Event coverage is currently partial."))
with st.expander(t("Detailed historical timeline")):
    history_timeline(historical,selected_events,period=historical_period,writing=selected)
with st.expander(t("Historical people, nations and events")):
    st.dataframe(historical,hide_index=True,use_container_width=True)
with st.expander(t("Location insights")):
    st.subheader(t("Location insights"))
    st.write(f"**{focus}**")
    st.caption(f"{len(arch_filtered)} {t('matching archaeological records')}")
    if not arch_filtered.empty:
        st.markdown("**" + t("Featured evidence") + "**")
        from archaeology import featured_evidence
        featured_evidence(arch_filtered)
    else:
        st.caption(t("No curated evidence matches these filters."))
    with st.expander(t("Book / writer details"), expanded=False):
        if selected.empty:
            st.warning(t("No books match these filters."))
        else:
            from book_study import book_study
            book_study(selected, key="atlas_study_book")
with st.expander(t("Event detail / video")):
    st.subheader(t("Event detail / video"))
    if selected_events.empty:
        st.write(t("No event records for the current selection."))
    else:
        local_events = selected_events[selected_events["place_id"] == places.loc[places["name"] == focus, "place_id"].iloc[0]] if focus in places["name"].values else selected_events
        event_options = local_events if not local_events.empty else selected_events
        event_name = st.selectbox(t("Choose an event"), event_options["event_name"].tolist(),format_func=t)
        event = selected_events[selected_events["event_name"] == event_name].iloc[0]
        st.write(f"**{t('Scripture')}:** {event['reference'].replace(event['book'], t(event['book']), 1)}")
        st.write(f"**{t('When')}:** {event['period_label']}")
        st.write(f"**{t('What happened')}:** {t(event['summary'])}")
        st.write(f"**{t('Location confidence')}:** {t(event['location_confidence'])}")
        if str(event["video_url"]).strip().startswith(("https://", "http://")):
            st.video(event["video_url"])
            disable_player_download()
        elif str(event["video_url"]).strip() and (ROOT / str(event["video_url"])).is_file():
            st.video(str(ROOT / event["video_url"]))
            disable_player_download()
            st.caption(t("Animated study presentation, not photorealistic reenactment. Use the player fullscreen control."))
        else:
            st.caption(t("No video attached."))

st.subheader(t("📊 Research tables"))
with st.expander(t("Bible books — filterable data"), expanded=False):
    display_books=selected.drop(columns=["writer_place_id", "testament"]).copy()
    for col in ("Book Name","Scripture Division"): display_books[col]=display_books[col].map(t)
    st.dataframe(display_books, column_config={col:t(col) for col in display_books.columns}, use_container_width=True, hide_index=True)
with st.expander(t("Events — filtered results"), expanded=False):
    display_events=selected_events.copy()
    for col in ("event_name","book","summary","location_confidence"): display_events[col]=display_events[col].map(t)
    event_labels={"event_name":t("Event"),"book":t("Book Name"),"reference":t("Reference"),"summary":t("Summary"),"location_confidence":t("Location confidence")}
    st.dataframe(display_events,column_config=event_labels,use_container_width=True,hide_index=True)
st.caption(t("Starter project: the source book table has 66 records, but the event layer currently has only 9 examples. Dates follow the supplied source's chronology and are not independent historical verification."))
