# Reading Lab — IELTS Academic Advanced

Aplicación estática en español e inglés. No necesita servidor, Python, cuenta, API, pago ni instalación para funcionar. Abra `index.html` en un navegador moderno o publique el contenido de este ZIP en GitHub Pages.

## Publicación gratuita en GitHub Pages
1. Descomprima el ZIP. En github.com inicie sesión y cree un repositorio público llamado `ielts-reading-lab`.
2. En el repositorio, seleccione Add file > Upload files. Cargue **los archivos que contiene el ZIP**, sin una carpeta exterior. Confirme con Commit changes.
3. Abra Settings > Pages. En Build and deployment seleccione Deploy from a branch; elija `main` y `/ (root)`. Pulse Save.
4. GitHub mostrará la URL de la publicación cuando esté disponible. Suele adoptar la forma `https://TU-USUARIO.github.io/ielts-reading-lab/`.
5. Abra esa URL desde el móvil o PC. No es necesario mantener una computadora encendida. El alojamiento depende de GitHub y de que el repositorio y Pages sigan disponibles.

## Material
- 85 simulacros/desafíos: 28 base, 28 extensiones, 28 desafíos de relectura con nuevas preguntas sobre los mismos textos y 1 examen de tres textos independientes. 255 instancias de lecturas y 3,400 ítems puntuables, 40 por simulacro.
- Aproximadamente 2,300–2,570 palabras por simulacro. 60 minutos en modo examen.
- 15 formatos de pregunta, incluyendo selección múltiple con dos respuestas (un punto por conjunto en esta aplicación), completar diagramas, tablas, notas, resúmenes y flujo.
- Corrección bilingüe, evidencia, dos ejemplos, vocabulario, revisión de errores y exportación/importación de progreso.
- Los diagramas SVG son esquemas didácticos, no fotografías ni gráficos experimentales.
- El banco es original, construido con plantillas académicas y contenido temático específico; las estructuras y algunos ítems se repiten entre temas y extensiones. Los estudios narrados son hipotéticos. Los años son etiquetas de organización, no exámenes reales de esos años. No se reproduce Cambridge IELTS 15–21. La dificultad y la banda calculada son orientativas, no están calibradas psicométricamente. No garantiza alcanzar Band 9.
- El examen oficial puede repartir puntos de otra forma en preguntas de múltiples respuestas; este banco usa 40 ítems de un punto cada uno.
- Los datos de avance se guardan en localStorage del navegador, no en la nube. Exporte el JSON e impórtelo para trasladar sus resultados a otro dispositivo. No suba su JSON privado a un repositorio público.

## Archivos
`index.html`, `style.css`, `app.js`, `bank.js`: sitio listo para publicar. `build.py`, `topics.tsv`, `details.tsv`: fuente editable del banco. Para regenerarlo, ejecute `python build.py`, `python advanced.py` y `python mastery.py`, en ese orden. El sitio no necesita ejecutar Python.

## Referencias oficiales de formato
https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-reading/
https://www.ielts.org/take-a-test/preparation-resources/sample-test-questions/academic-test
https://www.ielts.org/take-a-test/your-results/ielts-scoring-in-detail

## V3 — interfaz adaptable
- Índice de preguntas plegable, pestañas de lectura y preguntas en móvil, bloques de corrección por idioma y color.
- Conserva la clave de progreso local y el banco V2 sin cambios.
- Reemplazar los archivos en la raíz de GitHub Pages.
