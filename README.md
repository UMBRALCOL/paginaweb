# Sitio web de Umbral · www.grupoumbral.co

Sitio de Grupo Umbral S.A.S., en español (`/`) e inglés (`/en/`), publicado en Netlify.

## Carpetas

| Carpeta | Qué contiene |
|---|---|
| `sitio/` | Las páginas que se publican: Inicio, Ingredientes, Marca propia, Desarrollo, Maquiladores y Política de datos, en español y en inglés, más `sitemap.xml`, `robots.txt` y las imágenes para compartir el enlace. |
| `fuente/build.py` | Generador: todo el texto del sitio está aquí, en español e inglés (`T("español", "english")`). |
| `fuente/assets.json` | Estilos, logotipo, formularios y política de datos que usa el generador. |
| `fuente/img/` | Imágenes de vista previa para WhatsApp y redes (`og-umbral.png`, `og-umbral-en.png`). |
| `netlify.toml` | Le dice a Netlify que publique la carpeta `sitio/`. |

## Cómo se actualiza

1. Cambiar el texto en `fuente/build.py`.
2. Reconstruir: `python3 fuente/build.py sitio`
3. Guardar el cambio en GitHub (commit y push a `main`). Netlify publica solo en uno o dos minutos.

No se editan a mano los archivos de `sitio/`: el generador los reescribe.

## Formularios

- `maquiladores` (español) y `manufacturers` (inglés), con Netlify Forms.
- Avisos a ventas@grupoumbral.co: Netlify → Forms → Submission notifications.

## Reglas de contenido

Sin precios; sin nombres de plantas aliadas ni ingenios (Girones sí, por la cobertura); sin promesas de salud en gomitas; «con reemplazo de azúcar» en vez de «sin azúcar» como declaración. Identidad: navy #0B2152, verde #15784A, Montserrat y Archivo.
