# -*- coding: utf-8 -*-
"""Brief de proyecto para el sitio (ES/EN). Cada texto va como "español|english".
Los envíos llegan a Netlify Forms con el nombre de formulario «brief».
Versión pública del brief interno (artifact «Brief de proyectos Umbral»): sin señales
internas, sin evaluación ni base de proyectos, y sin ofrecer trámites ante el INVIMA."""
import json

def F(k, l, t, **o):
    d = {"k": k, "l": l, "t": t}; d.update(o); return d

CATS = [
 ("Endulzantes en polvo y blends SweetBlend™|Powder sweeteners and SweetBlend™ blends",
  "ALMONK, REPSTEVIA y SORVIA SweetBlend™; azúcar con reducción parcial|ALMONK, REPSTEVIA and SORVIA SweetBlend™; partially reduced sugar",
  "Mezcla en seco y envasado|Dry blending and packing"),
 ("Endulzantes y concentrados líquidos|Liquid sweeteners and concentrates",
  "Stevia y monk fruit líquidos en squeezer de 60, 125 y 250 ml|Liquid stevia and monk fruit in 60, 125 and 250 ml squeezers",
  "Mezcla en líquido, envasado y llenado|Liquid blending and filling"),
 ("Premezclas para panadería, pastelería y postres|Bakery, pastry and dessert premixes",
  "Pancakes, tortas, galletas, brownies y natilla|Pancakes, cakes, cookies, brownies and natilla",
  "Mezcla en seco; el cliente prepara la receta|Dry blending; the client prepares the recipe"),
 ("Bebidas en polvo y bebidas proteicas|Powder beverages and protein drinks",
  "Jugo en polvo, proteína clear, bebidas con colágeno o fibra|Powder juice, clear protein, drinks with collagen or fiber",
  "Mezcla en seco, granulado y envasado|Dry blending, granulation and packing"),
 ("Café, infusiones y concentrados|Coffee, infusions and concentrates",
  "Café con adaptógenos, infusiones y concentrados|Coffee with adaptogens, infusions and concentrates",
  "Tostión o mezcla, molienda y envasado|Roasting or blending, grinding and packing"),
 ("Gomitas y confitería|Gummies and confectionery",
  "Gomitas con o sin azúcar, masmelos y gelatinas|Gummies with or without sugar, marshmallows and jellies",
  "Cocción, depósito en moldes y secado|Cooking, depositing and drying"),
 ("Suplementos dietarios|Dietary supplements",
  "Cápsulas, tabletas y polvos: colágeno, magnesio, proteína|Capsules, tablets and powders: collagen, magnesium, protein",
  "Granulado, compresión o encapsulado en planta habilitada|Granulation, compression or encapsulation in an approved plant"),
 ("Snacks, barras y frutos secos|Snacks, bars and nuts",
  "Barras de cereal, barras de maní, turrones y maní recubierto|Cereal bars, peanut bars, nougat and coated peanuts",
  "Aglomerado, horneado y recubrimiento|Binding, baking and coating"),
 ("Chocolatería y coberturas|Chocolate and coatings",
  "Coberturas, tabletas, barras y grageas|Coatings, tablets, bars and dragées",
  "Temperado, moldeo y envasado|Tempering, moulding and packing"),
 ("Cereales y productos extruidos|Cereals and extruded products",
  "Cereal extruido, hojuelas con sabor y jarabes para cereal|Extruded cereal, flavored flakes and cereal syrups",
  "Extrusión, horneado y recubrimiento|Extrusion, baking and coating"),
 ("Untables, mermeladas, siropes y salsas|Spreads, jams, syrups and sauces",
  "Untables de cacao y avellana, mermeladas, siropes y salsas|Cocoa-hazelnut spreads, jams, syrups and sauces",
  "Cocción, mezcla y envasado en caliente|Cooking, blending and hot filling"),
 ("Postres y bases para helado|Desserts and ice cream bases",
  "Bases para helado con reemplazo de azúcar, natilla y postres lácteos|Ice cream bases with sugar replacement, natilla and dairy desserts",
  "Mezcla, pasteurización y envasado|Blending, pasteurization and packing"),
 ("Reducción de sodio|Sodium reduction",
  "Sustitutos de sal y soluciones para bajar el sodio|Salt substitutes and sodium-reduction solutions",
  "Mezcla en seco|Dry blending"),
 ("Ingredientes para su fórmula|Ingredients for your formula",
  "Fibras, inulina, proteína de suero WPC 80, azúcares y polioles|Fibers, inulin, WPC 80 whey protein, sugars and polyols",
  "Suministro a granel para su planta|Bulk supply for your plant"),
 ("Otra categoría|Other category", "Descríbala en el brief|Describe it in the brief", "Se define en el diagnóstico|Defined in the assessment"),
]

SECS = [
 ("01","Su empresa|Your company","Quién solicita y dónde se fabricaría el producto.|Who is asking and where the product would be made.",[
  F("razon","Razón social|Company name","text",r=1),
  F("nit","NIT|Tax ID","text",r=1),
  F("tipo","Tipo de empresa|Type of company","select",r=1,o=["Fabricante con planta propia|Manufacturer with its own plant","Marca sin planta (usa maquila)|Brand without a plant (uses contract manufacturing)","Distribuidor o importador|Distributor or importer","Emprendimiento en etapa temprana|Early-stage venture","Institución o programa de alimentación|Institution or feeding program","Otro|Other"]),
  F("contacto","Nombre de quien diligencia|Your name","text",r=1),
  F("cargo","Cargo|Position","text"),
  F("correo","Correo electrónico|Email","email",r=1),
  F("telefono","Teléfono o WhatsApp|Phone or WhatsApp","tel",r=1),
  F("ciudad","Ciudad|City","text",r=1),
  F("pais","País|Country","select",r=1,o=["Colombia|Colombia","México|Mexico","Chile|Chile","Perú|Peru","Ecuador|Ecuador","Otro país|Other country"]),
  F("ventas","Ventas anuales aproximadas|Approximate annual sales","select",o=["Menos de COP 500 millones|Under COP 500 million","COP 500 a 2.000 millones|COP 500 to 2,000 million","COP 2.000 a 10.000 millones|COP 2,000 to 10,000 million","Más de COP 10.000 millones|Over COP 10,000 million","Prefiere no decir|Prefer not to say"]),
  F("ya_cliente","¿Ya compra a Umbral?|Do you already buy from Umbral?","radio",o=["Sí|Yes","No|No"]),
  F("titular","Titular del registro sanitario|Holder of the sanitary registration","select",o=["La misma empresa|The same company","Otra empresa del grupo|Another group company","Aún no tiene registro|No registration yet","No sabe|Not sure"]),
  F("planta","Dónde se fabricaría|Where it would be made","select",r=1,o=["Planta propia|Own plant","Maquila de un tercero que ya usa|A contract manufacturer you already use","Aún no definido, que Umbral la consiga|Not defined yet, Umbral should find one"]),
  F("planta_desc","Si ya tiene planta o maquila, descríbala (ciudad y habilitaciones)|If you already have a plant or contract manufacturer, describe it (city and certifications)","textarea",full=1),
 ]),
 ("02","Qué necesita|What you need","Necesidad, estado actual y motivo. Marque todas las que apliquen.|Need, current status and reason. Check all that apply.",[
  F("necesidades","¿Qué necesita de Umbral?|What do you need from Umbral?","check",r=1,full=1,o=["Desarrollo de producto nuevo|New product development","Reformulación para reducir azúcar|Reformulation to reduce sugar","Reformulación para reducir sodio|Reformulation to reduce sodium","Reformulación para reducir grasa o calorías|Reformulation to reduce fat or calories","Sustitución de un ingrediente o proveedor|Replacing an ingredient or supplier","Escalamiento de laboratorio a planta|Scale-up from lab to plant","Maquila de un producto que ya tiene|Contract manufacturing of an existing product","Premezcla o blend para su fórmula|Premix or blend for your formula","Ingredientes para su fórmula|Ingredients for your formula","Etiquetado nutricional y sellos|Nutrition labeling and warning seals","Costeo y viabilidad|Costing and feasibility","Mejora de costo sin cambiar el perfil|Cost improvement without changing the profile"]),
  F("estado","Estado actual del producto|Current product status","radio",r=1,full=1,o=["Solo una idea|Just an idea","Fórmula preliminar|Preliminary formula","En pruebas de laboratorio|In lab trials","Piloto o prueba de planta|Pilot or plant trial","Ya se vende y se quiere mejorar|Already on sale and needs improvement"]),
  F("estado_desc","Describa en qué punto está|Describe where it stands","textarea",full=1),
  F("motivo","¿Por qué ahora?|Why now?","textarea",full=1,h="Mercado, regulación, cliente, costo, competencia o crecimiento.|Market, regulation, client, cost, competition or growth."),
  F("regulacion","Presiones que afectan el producto|Pressures affecting the product","check",full=1,o=["Sellos de advertencia|Front-of-pack warning seals","Impuesto saludable (IBUA/ICUI)|Health taxes (IBUA/ICUI)","Fortificación obligatoria (Decreto 380 de 2026)|Mandatory fortification (Decree 380 of 2026)","Requisito de un cliente o canal|Client or channel requirement","Exportación a otro país|Export to another country","Ninguna por ahora|None for now"]),
 ]),
 ("03","El producto|The product","Categoría, identidad y canal.|Category, identity and channel.",[
  F("categoria","Categoría de producto|Product category","select",r=1,full=1,cat=1,o=[c[0] for c in CATS]),
  F("nombre","Nombre del producto|Product name","text",r=1),
  F("marca","Marca comercial|Brand name","text"),
  F("forma","Forma física|Physical form","select",r=1,o=["Polvo|Powder","Líquido|Liquid","Sólido|Solid","Semisólido o untable|Semi-solid or spread","Gomita|Gummy","Barra|Bar","Tableta o cápsula|Tablet or capsule","Otra|Other"]),
  F("contenido","Contenido neto por unidad|Net content per unit","text",h="Ejemplo: 454 g, 60 ml, 25 g|Example: 454 g, 60 ml, 25 g"),
  F("empaque","Tipo de empaque|Packaging type","select",o=["Monodosis o sachet|Single-serve or sachet","Frasco|Jar","Bolsa flexible|Flexible bag","Doypack|Doypack","Caja|Box","Squeezer|Squeezer","Otro|Other"]),
  F("consumidor","Consumidor objetivo|Target consumer","text",h="Edad, perfil y necesidad|Age, profile and need"),
  F("momento","Momento de consumo|Consumption occasion","text"),
  F("beneficio","Beneficio principal para el consumidor|Main consumer benefit","textarea",full=1),
  F("referencia","Producto de referencia en el mercado|Reference product on the market","text",h="Marca, presentación y precio aproximado|Brand, size and approximate price"),
  F("canal","Canales de venta|Sales channels","check",full=1,o=["Retail o góndola|Retail","Tienda de barrio|Neighborhood stores","Horeca|Foodservice","Institucional o programas de alimentación|Institutional or feeding programs","E-commerce|E-commerce","Exportación|Export","Marca propia para un tercero|Private label for a third party"]),
  F("skus","Referencias (SKU) previstas|Planned SKUs","number"),
 ]),
 ("04","Ingredientes y endulzado|Ingredients and sweetening","Quién define la fórmula y qué ingredientes acepta o descarta.|Who defines the formula and which ingredients you accept or rule out.",[
  F("quien_formula","¿Quién define la fórmula?|Who defines the formula?","radio",r=1,full=1,o=["Umbral define la fórmula|Umbral defines the formula","El cliente define y Umbral ajusta|The client defines and Umbral adjusts","El cliente trae la fórmula completa|The client brings the full formula","Co-diseño con Umbral|Co-design with Umbral"]),
  F("ing_oblig","Ingredientes obligatorios|Mandatory ingredients","textarea"),
  F("ing_prohib","Ingredientes que no quiere usar|Ingredients you do not want","textarea"),
  F("proveedores","Proveedores de materias primas ya definidos|Raw material suppliers already defined","textarea",full=1),
  F("endulzado","Endulzantes que acepta|Sweeteners you accept","check",full=1,o=["Azúcar convencional|Regular sugar","Reducción parcial de azúcar|Partial sugar reduction","Stevia|Stevia","Monk fruit|Monk fruit","Alulosa|Allulose","Eritritol|Erythritol","Polioles o maltitol|Polyols or maltitol","Sin endulzante adicional|No added sweetener","Sin decidir, que Umbral recomiende|Undecided, Umbral should recommend"]),
  F("atributos","Atributos que debe cumplir|Attributes it must meet","check",full=1,o=["Sin gluten|Gluten-free","Vegano|Vegan","Kosher|Kosher","Halal|Halal","Orgánico|Organic","Sin OGM|Non-GMO","Sin conservantes|No preservatives","Sin colorantes artificiales|No artificial colors","Ninguno|None"]),
  F("alergenos","Alérgenos que debe considerar la línea|Allergens present in the line","text",h="Ejemplo: maní, leche, soya, gluten|Example: peanut, milk, soy, gluten"),
 ]),
 ("05","Lo que debe cumplir|Requirements","Declaraciones, sellos, registro, vida útil y mercados.|Claims, warning seals, registration, shelf life and markets.",[
  F("declaraciones","Declaraciones que quiere usar en el empaque|Claims you want on the pack","check",full=1,o=["Sin azúcar añadido|No added sugar","Bajo en azúcar|Low sugar","Bajo en sodio|Low sodium","Fuente de proteína|Source of protein","Fortificado con vitaminas o minerales|Fortified with vitamins or minerals","Declaración de salud o funcional|Health or functional claim","Ninguna por ahora|None for now"]),
  F("postura_sellos","Postura frente a los sellos de advertencia|Position on warning seals","radio",r=1,full=1,o=["Debe quedar sin sellos|Must have no seals","Acepta sellos si es necesario|Accepts seals if needed","Ya tiene sellos|Already has seals","No sabe, que Umbral evalúe|Not sure, Umbral should assess"]),
  F("tramite","Registro sanitario|Sanitary registration","radio",r=1,full=1,o=["Ya tiene registro sanitario|Already registered","Hay que tramitarlo|Needs to be obtained","No sabe|Not sure"]),
  F("regimen","Tipo de producto ante la autoridad sanitaria|Regulatory category","select",o=["Alimento convencional|Conventional food","Suplemento dietario|Dietary supplement","Alimento para propósitos especiales|Food for special purposes","No sabe|Not sure"]),
  F("certificaciones","Certificaciones o requisitos del cliente o canal|Client or channel certifications and requirements","textarea",h="BPM, halal, kosher, orgánico, auditorías|GMP, halal, kosher, organic, audits"),
  F("vida_util","Vida útil requerida (meses)|Required shelf life (months)","number"),
  F("almacenamiento","Condiciones de almacenamiento|Storage conditions","select",o=["Ambiente seco|Dry ambient","Refrigerado|Chilled","Congelado|Frozen","Controlado|Controlled"]),
  F("paises","Países de comercialización|Countries where it will be sold","textarea",full=1),
 ]),
 ("06","Sabor, textura y apariencia|Taste, texture and appearance","Perfil sensorial y procesos.|Sensory profile and processes.",[
  F("sabores","Sabores o notas deseadas|Desired flavors or notes","text"),
  F("dulzor","Dulzor frente a la referencia|Sweetness vs. the reference","select",o=["Más dulce|Sweeter","Igual|The same","Menos dulce, con perfil propio|Less sweet, with its own profile","Sin referencia|No reference"]),
  F("textura","Textura|Texture","text"),
  F("color","Color|Color","text"),
  F("aroma","Aroma|Aroma","text"),
  F("proceso","Procesos térmicos o mecánicos|Thermal or mechanical processes","check",full=1,o=["Horneado|Baking","Cocción|Cooking","Pasteurización|Pasteurization","Llenado en caliente|Hot fill","Extrusión|Extrusion","Mezcla en seco|Dry blending","Mezcla en líquido|Liquid blending","Congelado|Freezing","Temperado de chocolate|Chocolate tempering","Gelificación|Gelling","Sin proceso térmico|No thermal process"]),
  F("muestra","Referencia sensorial disponible|Available sensory reference","radio",full=1,o=["Tiene muestra física|Physical sample","Tiene descripción escrita|Written description","Solo tiene una idea|Only an idea"]),
 ]),
 ("07","Producción y volúmenes|Production and volumes","Lote, volumen, costo objetivo y modalidad.|Batch, volume, target cost and model.",[
  F("lote","Lote inicial (unidades o kilos)|First batch (units or kilos)","text",r=1),
  F("volumen","Volumen mensual proyectado|Projected monthly volume","text"),
  F("estacional","Estacionalidad o picos de venta|Seasonality or sales peaks","text",h="Ejemplo: diciembre, temporada escolar|Example: December, back to school"),
  F("costo","Costo objetivo por unidad (COP)|Target cost per unit (COP)","number"),
  F("empaque_estado","Estado del empaque|Packaging status","select",o=["Empaque definido|Packaging defined","Empaque por definir|Packaging to be defined","Empaque del cliente, que Umbral coordine|Client packaging, Umbral to coordinate"]),
  F("modalidad","Modalidad que prefiere|Preferred model","radio",full=1,o=["Llave en mano: Umbral contrata la planta y entrega producto terminado|Turnkey: Umbral contracts the plant and delivers finished product","Fórmula o premezcla para su propia planta|Formula or premix for your own plant","La planta le factura directamente a usted|The plant invoices you directly","Solo asesoría técnica|Technical advice only","Que Umbral recomiende|Umbral should recommend"]),
 ]),
 ("08","Precio y canal|Price and channel","Para contrastar el costo con el precio de venta.|To check cost against the selling price.",[
  F("pvp","Precio de venta al público objetivo (COP con IVA)|Target retail price (COP incl. VAT)","number"),
  F("margen","Margen bruto que espera (%)|Expected gross margin (%)","number"),
  F("condiciones","Condiciones del canal|Channel terms","textarea",full=1,h="Plazos de pago, descuentos, devoluciones, pedido mínimo|Payment terms, discounts, returns, minimum order"),
 ]),
 ("09","Calendario y presupuesto|Timeline and budget","Fechas y presupuesto del proyecto.|Project dates and budget.",[
  F("lanzamiento","Fecha de lanzamiento deseada|Desired launch date","date"),
  F("plazo","Plazo máximo|Latest acceptable date","date"),
  F("fecha_fija","¿La fecha es inamovible?|Is the date fixed?","radio",o=["Sí|Yes","No, es flexible|No, it is flexible","Depende del resultado|Depends on results"]),
  F("presupuesto","Presupuesto para el desarrollo y el primer lote|Budget for development and first batch","radio",r=1,full=1,o=["Aprobado|Approved","En aprobación|Pending approval","Necesito una propuesta para gestionarlo|I need a proposal to request it","Aún no definido|Not defined yet"]),
  F("aprobador","Quién aprueba la fórmula, el costo y el lote|Who approves formula, cost and batch","text"),
 ]),
 ("10","Expectativas y confidencialidad|Expectations and confidentiality","Lo que espera recibir y cómo protegemos la información.|What you expect to receive and how we protect the information.",[
  F("entregables","Entregables que espera|Expected deliverables","check",full=1,o=["Diagnóstico de viabilidad|Feasibility assessment","Ficha técnica|Technical data sheet","Fórmula y costeo por unidad|Formula and unit costing","Prototipos y pruebas|Prototypes and trials","Escalamiento a planta|Plant scale-up","Cálculo de sellos y tabla nutricional|Warning seals and nutrition facts","Estudio de vida útil|Shelf-life study","Acompañamiento en planta|On-site plant support"]),
  F("expectativas","Expectativas clave|Key expectations","textarea"),
  F("riesgos","Riesgos o preocupaciones que debemos conocer|Risks or concerns we should know","textarea"),
  F("debe_igual","Lo que debe quedar igual (si el producto ya existe)|What must stay the same (if the product exists)","textarea",full=1),
  F("ip","Propiedad de la fórmula|Formula ownership","radio",r=1,full=1,o=["Fórmula de Umbral con licencia de uso para mi marca|Umbral formula licensed for my brand","Quiero una fórmula exclusiva para mi marca|I want an exclusive formula for my brand","Por definir|To be defined"]),
  F("otros","Otros productos que quiere desarrollar después|Other products you want to develop later","textarea"),
  F("comentarios","Comentarios adicionales|Additional comments","textarea"),
  F("confid","Confidencialidad|Confidentiality","bool",r=1,full=1,l2="Acepto que la información de este brief se trate como confidencial para ambas partes.|I agree that the information in this brief is confidential for both parties."),
  F("habeas","Datos personales|Personal data","bool",r=1,full=1,l2="Autorizo a Grupo Umbral S.A.S. a tratar mis datos personales conforme a su __POL__ (Ley 1581 de 2012).|I authorize Grupo Umbral S.A.S. to process my personal data under its __POL__ (Colombian Law 1581 of 2012)."),
 ]),
]

def _p(s, L):
    a = s.split("|"); return a[0] if L == "es" else a[-1]

def keys():
    return [f["k"] for s in SECS for f in s[3]]

def data(L, pol_url):
    secs = []
    for num, t, d, campos in SECS:
        cs = []
        for f in campos:
            g = {"k": f["k"], "l": _p(f["l"], L), "t": f["t"]}
            for x in ("r", "full", "cat"):
                if f.get(x): g[x] = 1
            if "h" in f: g["h"] = _p(f["h"], L)
            if "o" in f: g["o"] = [_p(o, L) for o in f["o"]]
            if "l2" in f: g["l2"] = _p(f["l2"], L)
            cs.append(g)
        secs.append({"num": num, "t": _p(t, L), "d": _p(d, L), "c": cs})
    cats = [{"n": _p(a, L), "ej": _p(b, L), "pr": _p(c, L)} for a, b, c in CATS]
    tx = {
     "es": {"sel":"Seleccione…","req":"Este campo es obligatorio.","prev":"Anterior","next":"Siguiente","rev":"Revisar y enviar","of":"Sección {a} de {b}",
            "prog":"{a} de {b} secciones completas","final":"Revisión final","miss":"Faltan {n} campos obligatorios. Las secciones sin ✓ tienen campos pendientes.",
            "done":"Todo está completo. Revise la información antes de enviar.","send":"Enviar brief","sending":"Enviando…","none":"Sin datos",
            "ej":"Ejemplos","pr":"Proceso típico","pickcat":"Elija una categoría para ver ejemplos y proceso.",
            "okh":"Recibimos su brief","okp":"Gracias. Lo revisamos y le escribimos en dos días hábiles con los próximos pasos. Si tiene muestras, fotos o fichas técnicas, envíelas a ventas@grupoumbral.co citando el nombre del producto.",
            "new":"Diligenciar otro brief","err":"No se pudo enviar. Revise su conexión e intente de nuevo, o escríbanos a ventas@grupoumbral.co.",
            "pol":"política de tratamiento de datos","yes":"Sí","no":"No","saved":"Su avance se guarda en este navegador."},
     "en": {"sel":"Select…","req":"This field is required.","prev":"Back","next":"Next","rev":"Review and send","of":"Section {a} of {b}",
            "prog":"{a} of {b} sections complete","final":"Final review","miss":"{n} required fields are missing. Sections without ✓ have pending fields.",
            "done":"Everything is complete. Review the information before sending.","send":"Send brief","sending":"Sending…","none":"No data",
            "ej":"Examples","pr":"Typical process","pickcat":"Choose a category to see examples and process.",
            "okh":"We received your brief","okp":"Thank you. We will review it and write to you within two business days with next steps. If you have samples, photos or data sheets, send them to ventas@grupoumbral.co quoting the product name.",
            "new":"Fill in another brief","err":"The brief could not be sent. Check your connection and try again, or email ventas@grupoumbral.co.",
            "pol":"personal data policy","yes":"Yes","no":"No","saved":"Your progress is saved in this browser."},
    }[L]
    tx["polurl"] = pol_url
    return {"secs": secs, "cats": cats, "tx": tx, "lang": L}

CSS = r"""
.brf-intro{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:8px}
.brf-intro div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.brf-intro b{display:block;font-family:"Montserrat",sans-serif;color:var(--navy);font-size:17px}
.brf-intro span{color:var(--muted);font-size:15px}
.brf{display:grid;grid-template-columns:260px minmax(0,1fr);gap:24px;align-items:start;margin-top:28px}
.brf>*{min-width:0}
.brf-side{background:#fff;border:1px solid var(--line);border-radius:20px;padding:10px;position:sticky;top:90px}
.brf-side button{display:flex;gap:10px;align-items:center;width:100%;text-align:left;background:none;border:0;padding:9px 10px;border-radius:10px;font:500 15px "Archivo",sans-serif;color:var(--navy);cursor:pointer}
.brf-side button:hover{background:var(--paper)}
.brf-side button.on{background:var(--sky);font-weight:700}
.brf-side .n{font:700 12px "Montserrat",sans-serif;color:var(--muted);min-width:22px}
.brf-side .brf-ok{margin-left:auto;color:var(--green);font-weight:800}
.brf-bar{height:6px;background:var(--line);border-radius:4px;overflow:hidden;margin:12px 8px 6px}
.brf-bar i{display:block;height:100%;background:var(--green);transition:width .3s}
.brf-prog{font-size:13px;color:var(--muted);padding:0 10px 8px}
.brf-panel{background:#fff;border:1px solid var(--line);border-radius:24px;padding:clamp(20px,3.5vw,36px)}
.brf-panel h2{font-size:clamp(22px,2.4vw,28px)}
.brf-panel .sd{color:var(--muted);margin:6px 0 22px}
.brf-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 20px}
.brf-f.full{grid-column:1/-1}
.brf-f>label,.brf-f .lbl{display:block;font-weight:600;font-size:14.5px;margin-bottom:6px;color:var(--navy)}
.brf-f input:not([type=checkbox]):not([type=radio]),.brf-f select,.brf-f textarea{width:100%;font:16px "Archivo",sans-serif;padding:11px 12px;border:1px solid #C3CBDC;border-radius:12px;background:#fff;color:var(--navy)}
.brf-f textarea{resize:vertical;min-height:84px}
.brf-f input:focus,.brf-f select:focus,.brf-f textarea:focus{outline:2px solid var(--green);outline-offset:1px}
.brf-f small{display:block;color:var(--muted);font-size:13px;margin-top:4px}
.brf-opts{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:4px 16px}
.brf-op{display:flex;gap:9px;align-items:flex-start;font-size:15px;cursor:pointer;padding:4px 0;font-weight:400!important;color:var(--navy)}
.brf-op input{margin-top:4px;accent-color:var(--green);width:17px;height:17px;flex:none}
.brf-op a{color:var(--green)}
.brf-req{color:#B42318}
.brf-err{color:#B42318;font-size:13px;margin-top:4px}
.brf-cat{margin-top:10px;background:var(--mint);border-radius:12px;padding:10px 14px;font-size:14.5px}
.brf-cat dt{font-weight:700;color:var(--green);margin-top:4px}
.brf-cat dd{margin:0}
.brf-nav{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:26px;padding-top:18px;border-top:1px solid var(--line);flex-wrap:wrap}
.brf-nav .muted{color:var(--muted);font-size:14px}
.brf button.btn{border:0;cursor:pointer;font:inherit;font-weight:700}
.brf button.btn:disabled{opacity:.45;cursor:default}
.brf-rev{border-bottom:1px solid var(--line);padding:14px 0}
.brf-rev h3{font-size:16px}
.brf-rev dl{display:grid;grid-template-columns:240px 1fr;gap:4px 14px;margin-top:6px;font-size:15px}
.brf-rev dt{color:var(--muted)}
.brf-rev dd{margin:0}
.brf-note{border-left:4px solid var(--green);background:var(--mint);padding:12px 14px;border-radius:10px;margin:8px 0}
.brf-note.err{border-color:#B42318;background:#FDF0EE}
.brf-hp{position:absolute;left:-9999px}
@media (max-width:900px){.brf{grid-template-columns:1fr}.brf-side{position:static}.brf-intro{grid-template-columns:1fr}}
@media (max-width:620px){.brf-grid{grid-template-columns:1fr}.brf-rev dl{grid-template-columns:1fr}.brf-side .lst{display:flex;overflow-x:auto;gap:4px}.brf-side .lst button{flex:none;width:auto}.brf-side .lst .t{display:none}}
"""

JS = r"""
(function(){
var D=__DATA__,S=D.secs,N=S.length,X=D.tx,LS='umbral-brief-web-'+D.lang;
var V={},STEP=0,SHOW=false;
try{V=JSON.parse(localStorage.getItem(LS)||'{}')}catch(e){V={}}
function save(){try{localStorage.setItem(LS,JSON.stringify(V))}catch(e){}}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function fmt(v){return Array.isArray(v)?v.join(' · '):(typeof v==='boolean'?(v?X.yes:X.no):(v==null?'':v))}
function empty(f){var v=V[f.k];return f.t==='bool'?!v:Array.isArray(v)?!v.length:!String(v==null?'':v).trim()}
function miss(){var o=[];S.forEach(function(s,i){s.c.forEach(function(f){if(f.r&&empty(f))o.push({i:i,k:f.k})})});return o}
function done(i){return !miss().some(function(x){return x.i===i})}
function catInfo(v){var c=D.cats.filter(function(x){return x.n===v})[0];if(!c)return '<p style="margin:0;color:var(--muted)">'+esc(X.pickcat)+'</p>';
 return '<dl style="margin:0"><dt>'+esc(X.ej)+'</dt><dd>'+esc(c.ej)+'</dd><dt>'+esc(X.pr)+'</dt><dd>'+esc(c.pr)+'</dd></dl>'}
function field(f,m){
 var id='b_'+f.k,v=V[f.k],rq=f.r?' <span class="brf-req">*</span>':'',h=f.h?'<small>'+esc(f.h)+'</small>':'',
  er='<div class="brf-err"'+(m?'':' hidden')+'>'+esc(X.req)+'</div>',cl='brf-f'+(f.full?' full':''),c='';
 if(f.t==='bool'){var lab=esc(f.l2).replace('__POL__','<a href="'+X.polurl+'" target="_blank" rel="noopener">'+esc(X.pol)+'</a>');
  return '<div class="'+cl+'" data-f="'+f.k+'"><span class="lbl">'+esc(f.l)+rq+'</span><label class="brf-op"><input type="checkbox" data-k="'+f.k+'" data-b="1"'+(v?' checked':'')+'><span>'+lab+'</span></label>'+er+'</div>'}
 if(f.t==='textarea')c='<textarea id="'+id+'" data-k="'+f.k+'" rows="3">'+esc(v||'')+'</textarea>';
 else if(f.t==='select')c='<select id="'+id+'" data-k="'+f.k+'"><option value="">'+esc(X.sel)+'</option>'+f.o.map(function(o){return '<option'+(v===o?' selected':'')+'>'+esc(o)+'</option>'}).join('')+'</select>';
 else if(f.t==='radio')c='<div class="brf-opts">'+f.o.map(function(o){return '<label class="brf-op"><input type="radio" name="'+f.k+'" data-k="'+f.k+'" value="'+esc(o)+'"'+(v===o?' checked':'')+'><span>'+esc(o)+'</span></label>'}).join('')+'</div>';
 else if(f.t==='check')c='<div class="brf-opts">'+f.o.map(function(o){return '<label class="brf-op"><input type="checkbox" data-k="'+f.k+'" data-m="1" value="'+esc(o)+'"'+((v||[]).indexOf(o)>=0?' checked':'')+'><span>'+esc(o)+'</span></label>'}).join('')+'</div>';
 else c='<input id="'+id+'" data-k="'+f.k+'" type="'+f.t+'" value="'+esc(v||'')+'"'+(f.t==='email'?' autocomplete="email"':'')+'>';
 var lb=(f.t==='radio'||f.t==='check')?'<span class="lbl">'+esc(f.l)+rq+'</span>':'<label for="'+id+'">'+esc(f.l)+rq+'</label>';
 return '<div class="'+cl+'" data-f="'+f.k+'">'+lb+c+h+(f.cat?'<div class="brf-cat" id="brfCat">'+catInfo(v)+'</div>':'')+er+'</div>'}
function review(){return S.map(function(s){var r=s.c.filter(function(f){return f.t!=='bool'}).map(function(f){var x=fmt(V[f.k]);return x?'<dt>'+esc(f.l)+'</dt><dd>'+esc(x)+'</dd>':''}).join('');
 return '<div class="brf-rev"><h3>'+s.num+' · '+esc(s.t)+'</h3><dl>'+(r||'<dt>'+esc(X.none)+'</dt><dd></dd>')+'</dl></div>'}).join('')}
var $=function(id){return document.getElementById(id)};
function side(){var ms=miss(),okc=N-new Set(ms.map(function(x){return x.i})).size;
 $('brfSteps').innerHTML=S.map(function(s,i){return '<button type="button" data-i="'+i+'" class="'+(i===STEP?'on':'')+'"><span class="n">'+s.num+'</span><span class="t">'+esc(s.t)+'</span>'+(done(i)?'<span class="brf-ok">✓</span>':'')+'</button>'}).join('')+
  '<button type="button" data-i="'+N+'" class="'+(STEP===N?'on':'')+'"><span class="n">→</span><span class="t">'+esc(X.rev)+'</span></button>';
 $('brfBar').style.width=Math.round(okc/N*100)+'%';$('brfProg').textContent=X.prog.replace('{a}',okc).replace('{b}',N)}
function render(){side();var sec=$('brfSec'),ms=miss();
 if(STEP<N){var s=S[STEP],mk={};ms.forEach(function(x){if(x.i===STEP)mk[x.k]=1});
  sec.innerHTML='<h2>'+s.num+' · '+esc(s.t)+'</h2><p class="sd">'+esc(s.d)+'</p><div class="brf-grid">'+s.c.map(function(f){return field(f,SHOW&&mk[f.k])}).join('')+'</div>';
  $('brfCnt').textContent=X.of.replace('{a}',STEP+1).replace('{b}',N);$('brfNext').textContent=STEP===N-1?X.rev:X.next;$('brfNext').hidden=false}
 else{sec.innerHTML='<h2>'+esc(X.rev)+'</h2><p class="sd">'+esc(ms.length?X.miss.replace('{n}',ms.length):X.done)+'</p>'+review()+
  '<div id="brfMsg"></div><div style="margin-top:20px"><button type="button" class="btn" id="brfSend"'+(ms.length?' disabled':'')+'>'+esc(X.send)+'</button></div>';
  $('brfCnt').textContent=X.final;$('brfNext').hidden=true}
 $('brfPrev').disabled=STEP===0}
function go(i){STEP=Math.max(0,Math.min(N,i));render();var t=$('brief');if(t)t.scrollIntoView({behavior:'smooth',block:'start'})}
function onCh(e){var el=e.target,k=el.dataset.k;if(!k)return;
 if(el.dataset.m)V[k]=[].slice.call(document.querySelectorAll('[data-k="'+k+'"][data-m]:checked')).map(function(x){return x.value});
 else if(el.dataset.b)V[k]=el.checked;else V[k]=el.value;save();
 var w=el.closest('[data-f]');if(w){var r=w.querySelector('.brf-err');if(r)r.hidden=true}
 if(k==='categoria'){var c=$('brfCat');if(c)c.innerHTML=catInfo(el.value)}side()}
function send(){var ms=miss();if(ms.length){SHOW=true;go(ms[0].i);return}
 var b=$('brfSend');b.disabled=true;b.textContent=X.sending;
 var p=new URLSearchParams();p.append('form-name','brief');p.append('bot-field',$('brfHp').value||'');p.append('idioma',D.lang);
 S.forEach(function(s){s.c.forEach(function(f){var v=V[f.k];p.append(f.k,Array.isArray(v)?v.join(' | '):(typeof v==='boolean'?(v?X.yes:X.no):(v==null?'':v)))})});
 p.append('resumen',S.map(function(s){return s.num+' '+s.t+'\n'+s.c.filter(function(f){return f.t!=='bool'&&fmt(V[f.k])}).map(function(f){return '- '+f.l+': '+fmt(V[f.k])}).join('\n')}).join('\n\n'));
 fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:p.toString()})
 .then(function(r){if(!r.ok)throw 0;V={};try{localStorage.removeItem(LS)}catch(e){}
  $('brfSec').innerHTML='<h2>'+esc(X.okh)+'</h2><div class="brf-note">'+esc(X.okp)+'</div><div style="margin-top:18px"><button type="button" class="btn line" id="brfNew">'+esc(X.new)+'</button></div>';
  $('brfNav').hidden=true;$('brfSide').hidden=true})
 .catch(function(){$('brfMsg').innerHTML='<div class="brf-note err">'+esc(X.err)+'</div>';b.disabled=false;b.textContent=X.send})}
$('brfSteps').addEventListener('click',function(e){var b=e.target.closest('button[data-i]');if(b){SHOW=false;go(+b.dataset.i)}});
$('brfPrev').addEventListener('click',function(){go(STEP-1)});
$('brfNext').addEventListener('click',function(){go(STEP+1)});
var sec=$('brfSec');sec.addEventListener('input',onCh);sec.addEventListener('change',onCh);
sec.addEventListener('click',function(e){if(e.target.id==='brfSend')send();if(e.target.id==='brfNew'){$('brfNav').hidden=false;$('brfSide').hidden=false;STEP=0;SHOW=false;render()}});
var q=location.hash.match(/cat=([^&]+)/);if(q){var cn=decodeURIComponent(q[1]);if(D.cats.some(function(c){return c.n===cn})){V.categoria=cn;save()}}
render();
})();
"""

def static_form(L):
    """Formulario oculto para que Netlify detecte el formulario «brief» y sus campos."""
    names = ["idioma"] + keys() + ["resumen"]
    inputs = "".join('<input name="{}">'.format(n) for n in names if n not in ("resumen",)) + '<textarea name="resumen"></textarea>'
    return '<form name="brief" data-netlify="true" netlify-honeypot="bot-field" hidden><input name="bot-field">{}</form>'.format(inputs)

def body_html(L, pol_url, hero):
    d = data(L, pol_url)
    es = L == "es"
    intro = ('<div class="brf-intro"><div><b>{a}</b><span>{ap}</span></div><div><b>{b}</b><span>{bp}</span></div><div><b>{c}</b><span>{cp}</span></div></div>').format(
        a="10 secciones" if es else "10 sections", ap="Unos 15 minutos. Solo lo marcado con * es obligatorio." if es else "About 15 minutes. Only fields marked * are required.",
        b="Confidencial" if es else "Confidential", bp="La información se usa solo para evaluar su proyecto." if es else "Used only to assess your project.",
        c="Respuesta en dos días hábiles" if es else "Reply within two business days", cp="Le escribimos con los próximos pasos y, si aplica, una propuesta." if es else "We write back with next steps and, where it fits, a proposal.")
    app = '''<section class="tight" id="brief"><div class="wrap">{intro}
<div class="brf">
  <aside class="brf-side" id="brfSide" aria-label="{al}"><div class="lst" id="brfSteps"></div><div class="brf-bar"><i id="brfBar"></i></div><div class="brf-prog" id="brfProg"></div></aside>
  <div class="brf-panel"><div id="brfSec" aria-live="polite"></div>
    <div class="brf-nav" id="brfNav"><button type="button" class="btn line" id="brfPrev">{pv}</button><span class="muted" id="brfCnt"></span><button type="button" class="btn" id="brfNext">{nx}</button></div>
    <input class="brf-hp" id="brfHp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p style="color:var(--muted);font-size:13px;margin-top:14px">{sv}</p>
  </div>
</div>
<noscript><p>{ns}</p></noscript>
{sf}
</div></section>
<style>{css}</style>
<script>{js}</script>'''.format(intro=intro, al="Secciones del brief" if es else "Brief sections", pv=d["tx"]["prev"], nx=d["tx"]["next"], sv=d["tx"]["saved"],
        ns="Para diligenciar el brief active JavaScript o escríbanos a ventas@grupoumbral.co." if es else "Please enable JavaScript or email ventas@grupoumbral.co.",
        sf=static_form(L), css=CSS, js=JS.replace("__DATA__", json.dumps(d, ensure_ascii=False).replace("</", "<\\/")))
    return hero + app
