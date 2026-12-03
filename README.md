# CualEsMiCuil.com.ar

Portal argentino de trámites y herramientas. El sitio estático se genera con Python 3 y las calculadoras funcionan en el navegador. El proyecto incluye el código fuente, el sitio generado en `dist/` y un workflow de GitHub Pages.

## 1. Subir a GitHub

1. Creá un repositorio nuevo (por ejemplo, `cualesmicuil`) con rama principal `main`. Podés usar un repositorio público para GitHub Pages gratuito.
2. Descomprimí el ZIP y subí **el contenido de la carpeta**, con `.github/workflows/pages.yml` en la raíz del repositorio. Si usás la terminal, `git add -A` incluye el workflow.
3. En **Settings → Pages → Build and deployment**, seleccioná **GitHub Actions**. Si el primer intento se ejecutó antes de habilitar Pages, volvé a ejecutarlo desde la pestaña **Actions**.
4. En **Settings → Pages → Custom domain**, escribí **cualesmicuil.com.ar** y guardá. Si GitHub te solicita verificar la titularidad, agregá a Cloudflare el TXT exacto que GitHub muestre en la verificación de dominio para tu cuenta.

Ejemplo desde la carpeta descomprimida, con un repositorio nuevo y vacío:

```bash
git init -b main
git add -A
git commit -m "Publicación inicial de CualEsMiCuil"
git remote add origin https://github.com/TU_USUARIO/cualesmicuil.git
git push -u origin main
```

El workflow publica solamente `dist/`. El dominio definitivo es necesario para verificar el sitio completo, ya que los enlaces internos apuntan a rutas desde la raíz.

## 2. Configurar Cloudflare DNS

Agregá la zona `cualesmicuil.com.ar` a Cloudflare. Si aún no delegaste el dominio, usá en NIC Argentina los dos nameservers asignados específicamente a esta zona. Cuando la zona esté activa, agregá estos registros. Sustituí `TU_USUARIO` por el propietario del repositorio en GitHub.

| Tipo | Nombre | Destino | Proxy |
|---|---|---|---|
| A | @ | 185.199.108.153 | Solo DNS |
| A | @ | 185.199.109.153 | Solo DNS |
| A | @ | 185.199.110.153 | Solo DNS |
| A | @ | 185.199.111.153 | Solo DNS |
| CNAME | www | TU_USUARIO.github.io | Solo DNS |

Reemplazá registros A, AAAA o CNAME preexistentes para esos nombres que apunten a un alojamiento distinto. Conservá los registros de correo y los TXT de verificación. Esperá que GitHub Pages confirme el DNS y habilitá **Enforce HTTPS** cuando esté disponible.

- [Configurar un dominio personalizado en GitHub Pages](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)
- [Habilitar HTTPS en GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https)

## 3. Comprobar el lanzamiento

Ejecutá las comprobaciones una vez que el DNS esté propagado y que el certificado se haya emitido.

```bash
curl -I https://cualesmicuil.com.ar/
curl -I https://cualesmicuil.com.ar/robots.txt
curl -I https://cualesmicuil.com.ar/sitemap.xml
curl -I https://cualesmicuil.com.ar/pagina-inexistente/
curl -IL https://www.cualesmicuil.com.ar/
```

Esperá HTTP 200 en las tres primeras URLs, 404 en la ruta inexistente y que `www` termine en el dominio raíz HTTPS. Abrí una ventana privada y probá la calculadora, la copia del resultado y los enlaces oficiales desde un celular.

En Search Console, agregá una **propiedad de dominio**, verificá el TXT que indique Google y enviá el sitemap `https://cualesmicuil.com.ar/sitemap.xml`. Inspeccioná primero la portada, `/cuil-por-dni/`, `/validar-cuil/` y `/constancia-cuil/`. Confirmá que el rastreo público esté habilitado y que Google seleccione las canónicas esperadas.

## Mantenimiento

Editá `build.py`, `expansion.py` o los recursos en `dist/assets/`. Para regenerar y verificar el sitio:

```bash
python3 -B build.py
python3 -B verify.py
python3 -m http.server 8000 --directory dist
```

Abrí `http://localhost:8000/`. La rama `main` vuelve a publicar con cada push. El contacto editorial queda pendiente de una dirección real.

## Analítica

El sitio carga Microsoft Clarity (`zn2w0aub3v`) con los formularios y sus resultados enmascarados. Las páginas sin herramientas también cargan Google Tag Manager (`GTM-MM8TP63F`), que tiene publicada la etiqueta de GA4 `G-R4J8GP2BLH`. La portada, las calculadoras y los validadores omiten el contenedor porque su configuración publicada habilita la detección automática de datos proporcionados por usuarios.
