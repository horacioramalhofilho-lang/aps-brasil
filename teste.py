from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=shutil.which("chromium"))
    page = browser.new_page(viewport={"width":390,"height":844})
    page.goto(Path(__file__).with_name("index.html").as_uri())
    def check(form, values, expected):
        box = page.locator("#"+form)
        for i,v in enumerate(values):
            field = box.locator("input,textarea,select").nth(i)
            if isinstance(v,tuple):
                field.select_option(index=v[0])
            else:
                field.fill(str(v))
        box.locator("button[type=submit]").click()
        actual = box.locator("output").inner_text()
        assert expected in actual, actual
        assert page.evaluate("document.body.scrollWidth<=innerWidth")
    page.click("#example")
    assert "87,5%" in page.inner_text("output")
    check("rates",["",0,0,1,2,0,0],"Sem denominador")
    assert "excede" in page.inner_text("output")
    page.click("text=Calculadoras")
    check("bmi",[80,2],"20 kg")
    check("renal",[(2,),60,1],"86,16")
    check("renal",[(1,),50,0.7],"105,3")
    page.click("nav >> text=Encaminhamentos")
    check("letter",["Urologia","Cálculo","","","Avaliação","",(2,)],"CALCULO")
    page.click("nav >> text=Gestão")
    check("flow",[10,5,20],"excedentes: 5")
    check("plan",["Fila","Revisar","Equipe A","2027-01-02"],"02/01/2027")
    page.click("nav >> text=Protocolos")
    assert page.get_by_text("Suspeita de doença renal crônica").is_visible()
    page.click("nav >> text=SOAP")
    for key,value in dict(historia="Dor",exame="Exame fictício",avaliacao="Hipótese",conduta="Reavaliar").items():
        page.fill("#soap [name="+key+"]",value)
    page.click("#soap button[type=submit]")
    assert "A - Avaliação" in page.input_value("#note")
    page.on("dialog",lambda d:d.accept())
    page.click("#sendNote")
    assert "Hipótese" in page.locator("#letter textarea").first.input_value()
    page.click("nav >> text=SOAP")
    page.click("text=Novo atendimento")
    assert not page.input_value("#note") and not page.locator("#letter textarea").first.input_value()
    browser.close()
