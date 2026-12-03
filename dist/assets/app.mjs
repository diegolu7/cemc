import { calculate, candidate, estimateCuil, prefixes, validate } from './engine.mjs';
const form = document.querySelector('form[data-tool]');
if (form) {
  const field = form.querySelector('input');
  const gender = form.querySelector('select[data-gender]');
  const prefix = form.querySelector('select');
  const constancia = form.querySelector('[data-result-constancia]');
  const output = form.querySelector('.output');
  const status = form.querySelector('.status');
  const mode = form.dataset.tool;
  let resultCount = 0;
  const show = message => { status.textContent = message; };
  form.addEventListener('input', () => {
    output.replaceChildren();
    if (constancia) constancia.hidden = true;
    show('');
    field.removeAttribute('aria-invalid');
    gender?.removeAttribute('aria-invalid');
  });
  const addResult = (target, value) => {
    const row = document.createElement('div');
    row.className = 'result';
    const number = document.createElement('strong');
    resultCount += 1;
    number.id = 'candidate-number-' + resultCount;
    number.textContent = value;
    const button = document.createElement('button');
    button.id = 'copy-candidate-' + resultCount;
    button.type = 'button';
    button.className = 'copy';
    button.textContent = 'Copiar';
    button.setAttribute('aria-labelledby', button.id + ' ' + number.id);
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(value);
        show('Candidato copiado.');
      } catch {
        show('Seleccioná el número para copiarlo manualmente.');
      }
    });
    row.append(number, button);
    target.append(row);
  };
  form.addEventListener('submit', event => {
    event.preventDefault();
    output.replaceChildren();
    if (constancia) constancia.hidden = true;
    field.removeAttribute('aria-invalid');
    gender?.removeAttribute('aria-invalid');
    try {
      if (gender) {
        if (!gender.value) {
          gender.setAttribute('aria-invalid', 'true');
          show('Elegí el género según tu DNI.');
          gender.focus();
          return;
        }
        const { historic, alternatives } = estimateCuil(field.value, gender.value);
        if (historic) {
          show('CUIL estimado según la regla histórica.');
          addResult(output, historic);
          const details = document.createElement('details');
          const summary = document.createElement('summary');
          summary.textContent = '¿Tu CUIL se asignó desde 2021?';
          const explanation = document.createElement('p');
          explanation.textContent = 'Desde 2021, ANSES asigna los nuevos prefijos de forma aleatoria, sin relación con el género. Confirmá cuál te asignaron con la constancia oficial.';
          details.append(summary, explanation);
          alternatives.forEach(value => addResult(details, value));
          output.append(details);
        } else {
          show(alternatives.length + ' combinaciones posibles.');
          alternatives.forEach(value => addResult(output, value));
        }
        constancia.hidden = false;
        return;
      }
      if (mode.startsWith('validar')) {
        const result = validate(field.value);
        const known = (mode === 'validar-cuil' ? prefixes : [...prefixes, '30', '33', '34']).includes(result.prefix);
        show((result.checksum ? 'Dígito verificador correcto.' : 'Dígito verificador incorrecto.') +
          (known ? ' Prefijo contemplado por esta herramienta.' : ' Prefijo fuera del catálogo de esta herramienta.'));
        return;
      }
      const raw = field.value.replace(/[-.\s]/g, '');
      let values;
      if (mode === 'calculadora-cuit' && /^\d{10}$/.test(raw) && /^[\d.\s-]+$/.test(field.value)) {
        if (!/^(20|23|24|27|30|33|34)/.test(raw)) throw new Error('Ingresá una base con un prefijo contemplado por la herramienta.');
        values = [candidate(raw)].filter(Boolean);
      } else {
        values = calculate(field.value, prefix?.value);
      }
      show(values.length ? (values.length === 1 ? '1 candidato matemático.' : values.length + ' candidatos matemáticos.') : 'La combinación ingresada no tiene un dígito verificador válido.');
      values.forEach(value => addResult(output, value));
    } catch (error) {
      field.setAttribute('aria-invalid', 'true');
      show(error.message);
      field.focus();
    }
  });
  form.querySelector('fieldset').disabled = false;
}
