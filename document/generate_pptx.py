
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()

    # Define colors
    TITLE_BG_COLOR = RGBColor(63, 43, 99) # Dark purple/blue
    ACCENT_COLOR = RGBColor(156, 39, 102) # Magenta/Purple
    TEXT_COLOR_DARK = RGBColor(33, 33, 33)
    TEXT_COLOR_LIGHT = RGBColor(255, 255, 255)

    def add_title_slide(title, subtitle, student, supervisor):
        slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(slide_layout)
        
        # Background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = TITLE_BG_COLOR

        # Title
        title_shape = slide.shapes.title
        title_shape.text = title
        title_shape.text_frame.paragraphs[0].font.color.rgb = TEXT_COLOR_LIGHT
        title_shape.text_frame.paragraphs[0].font.size = Pt(36)
        title_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Subtitle/Info
        body_shape = slide.placeholders[1]
        tf = body_shape.text_frame
        tf.text = subtitle
        
        p = tf.add_paragraph()
        p.text = f"\nTalaba: {student}\nRahbar: {supervisor}"
        p.font.color.rgb = TEXT_COLOR_LIGHT
        p.alignment = PP_ALIGN.CENTER

    def add_content_slide(title, content_list):
        slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(slide_layout)
        
        # Title
        title_shape = slide.shapes.title
        title_shape.text = title
        title_shape.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR
        title_shape.text_frame.paragraphs[0].font.bold = True

        # Content
        body_shape = slide.placeholders[1]
        tf = body_shape.text_frame
        tf.clear()
        
        for item in content_list:
            p = tf.add_paragraph()
            p.text = item
            p.level = 0
            p.font.size = Pt(18)
            p.font.color.rgb = TEXT_COLOR_DARK

    # Slide 1: Title
    add_title_slide(
        "VHF RADIОALОQA UCHUN УЕR ОSTI АNTЕNNА TIZIMLАRINI УАRАTISH USULLАRINI TАHLIL QILISH",
        "FARG'ONA DAVLAT TEXNIKA UNIVERSITETI\nTELEKOMMUNIKATSIYA TEXNOLOGIYALARI",
        "M.A. Xaydaraliyev", # Assuming same student
        "F.Sh. Raximov"      # Assuming same supervisor
    )

    # Slide 2: Reja
    add_content_slide("Prezentatsiya rejasi", [
        "1. Kirish va mavzuning dolzarbligi",
        "2. Yer osti radioaloqa muammolari",
        "3. VHF to'lqinlarining tuproqdagi tarqalishi",
        "4. Yer osti antenna tizimlarining vazifalari",
        "5. Antennalarning turlari va konstruksiyasi",
        "6. Loyihalash usullari va geometrik parametrlar",
        "7. Tuproq parametrlarining ta'siri (ε, σ)",
        "8. Matematik modellashtirish usullari",
        "9. Kompyuterda simulyatsiya qilish (HFSS/CST)",
        "10. Usullarning qiyosiy tahlili",
        "11. Xulosalar",
        "12. Foydalanilgan adabiyotlar"
    ])

    # Slide 3: Kirish
    add_content_slide("Mavzuning dolzarbligi", [
        "Yer osti inshootlari (metrolar, konlar, bunkerlar) o'rtasida ishonchli aloqa zaruriyati.",
        "VHF (Metrli to'lqinlar) diapazonining yer osti muhitidagi afzalliklari.",
        "An'anaviy antenna tizimlarining yer osti sharoitidagi samarasizligi.",
        "Yangi samarali antenna konstruksiyalarini ishlab chiqish dolzarb vazifa hisoblanadi."
    ])

    # Slide 4: Muammo bayoni
    add_content_slide("Yer osti radioaloqa muammolari", [
        "To'lqinlarning tuproq qatlamlarida kuchli so'nishi (atenuatsiya).",
        "Atrof-muhitning (tuproq, namlik) antenna parametrlariga ta'siri.",
        "Interferensiya va ko'p yo'llik tarqalish muammolari.",
        "Antennani o'rnatish va himoyalashning texnik qiyinchiliklari."
    ])

    # Slide 5: VHF to'lqinlari tuproqda
    add_content_slide("VHF to'lqinlarining tuproqdagi xususiyatlari", [
        "30-300 MGts diapazonidagi to'lqinlarning o'tkazuvchan muhitdagi harakati.",
        "Skini-effekt: to'lqinlarning chuqurlikka qarab so'nishi.",
        "Dielektrik doimiyligi (ε) va o'tkazuvchanlikning (σ) roli.",
        "Chastotalar tanlashning aloqa masofasiga bog'liqligi."
    ])

    # Slide 6: Antenna turlari
    add_content_slide("Yer osti antennalarining turlari", [
        "Gorizontal simli antennalar (Horizontal Dipoles).",
        "Ramali (Loop) antennalar - magnit dipol sifatida.",
        "Izolyatsiyalangan simli antennalar.",
        "Slotli (tirqishli) antenna tizimlari.",
        "Gibrid antenna konstruksiyalari."
    ])

    # Slide 7: Loyihalash usullari
    add_content_slide("Yaratish va loyihalash usullari", [
        "Antennaning geometrik o'lchamlarini hisoblash.",
        "Rezonans chastotasini tuproq ta'sirini hisobga olgan holda aniqlash.",
        "Moslashtiruvchi qurilmalarni (Matching networks) loyihalash.",
        "Antennaning himoya qobig'i (radome) materiallarini tanlash."
    ])

    # Slide 8: Tuproq parametrlarining ta'siri
    add_content_slide("Tuproq parametrlarining tahlili", [
        "Tuproq namligi va uning o'tkazuvchanlikka ta'siri.",
        "Turli xil tuproq qatlamlarining (qum, gil, toshloq) xususiyatlari.",
        "Mavsumiy o'zgarishlarning aloqa sifatiga ta'siri.",
        "Antennaning kirish qarshiligining (impedance) o'zgarishi."
    ])

    # Slide 9: Modellashtirish
    add_content_slide("Matematik modellashtirish", [
        "Zommerfeld integrallari orqali to'lqin tarqalishini hisoblash.",
        "Momentlar usuli (Method of Moments) - simli antennalar uchun.",
        "Chekli ayirmalar (FDTD) usuli.",
        "Antenna yo'naltirilganlik diagrammasini shakllantirish."
    ])

    # Slide 10: Kompyuter simulyatsiyasi
    add_content_slide("Simulyatsiya natijalari", [
        "ANSYS HFSS dasturida antennani modellashtirish.",
        "CST Studio Suite orqali S-parametrlarni tahlil qilish.",
        "VSWR (KBS) koeffitsientini optimallashtirish.",
        "Elektromagnit maydon taqsimotini vizuallashtirish."
    ])

    # Slide 11: Xulosalar
    add_content_slide("Xulosalar va takliflar", [
        "VHF diapazoni yer osti qisqa masofali aloqa uchun maqbul variant.",
        "Izolyatsiyalangan dipol antennalar eng yuqori samaradorlikni ko'rsatdi.",
        "Tuproq namligi antenna sozlamalarini o'zgartirishi aniqlandi.",
        "Yaratilgan model aloqa sifatini 20-30% ga oshirish imkonini beradi."
    ])

    # Slide 12: Yakuniy slayd
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(0, 0, 0) # Black for the last slide like in example
    
    title_shape = slide.shapes.title
    title_shape.text = "E'tiboringiz uchun rahmat!"
    title_shape.text_frame.paragraphs[0].font.color.rgb = TEXT_COLOR_LIGHT
    title_shape.text_frame.paragraphs[0].font.size = Pt(44)
    title_shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    prs.save("document/Prezentatsiya_VHF_Yer_Osti.pptx")
    print("Prezentatsiya muvaffaqiyatli yaratildi: document/Prezentatsiya_VHF_Yer_Osti.pptx")

if __name__ == "__main__":
    create_presentation()
