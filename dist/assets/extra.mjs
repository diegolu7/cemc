const money = new Intl.NumberFormat('es-AR', { style: 'currency', currency: 'ARS' });
const format = value => money.format(value);

function validAccountChecksum(value) {
  if (!/^\d{22}$/.test(value) || /^0+$/.test(value)) return false;
  return [value.slice(0, 8), value.slice(8)].every(block => {
    const body = [...block.slice(0, -1)].reverse();
    const sum = body.reduce((total, digit, index) => total + Number(digit) * [3, 1, 7, 9][index % 4], 0);
    return (10 - sum % 10) % 10 === Number(block.at(-1));
  });
}

export function validCbu(value) {
  return !value.startsWith('000') && validAccountChecksum(value);
}

export function validCvu(value) {
  return value.startsWith('000') && value[8] === '0' && validAccountChecksum(value);
}

export function calculateExtra(tool, value) {
  const number = key => Number(value(key));
  const base = number('base');
  switch (tool) {
    case 'validar-cbu':
      return validCbu(value('clave').replace(/\s/g, '')) ? 'Formato y dígitos verificadores correctos.' : 'El formato o los dígitos verificadores no coinciden.';
    case 'validar-cvu': {
      const code = value('clave').replace(/\s/g, '');
      return validCvu(code) ? 'Formato y dígitos verificadores correctos.' : 'El formato o los dígitos verificadores no coinciden.';
    }
    case 'calcular-edad': {
      const before = value('nacimiento');
      const after = value('referencia');
      const [year, month, day] = before.split('-').map(Number);
      const [referenceYear, referenceMonth, referenceDay] = after.split('-').map(Number);
      if (referenceYear < year || (referenceYear === year && (referenceMonth < month || (referenceMonth === month && referenceDay < day)))) throw new Error('La fecha de referencia debe ser igual o posterior al nacimiento.');
      const pending = referenceMonth < month || (referenceMonth === month && referenceDay < day);
      const years = referenceYear - year - Number(pending);
      return years + (years === 1 ? ' año cumplido.' : ' años cumplidos.');
    }
    case 'calcular-aguinaldo': {
      const worked = number('dias');
      const semester = number('periodo');
      if (![181, 182, 184].includes(semester)) throw new Error('Ingresá 181, 182 o 184 días totales según el semestre.');
      if (worked > semester) throw new Error('Los días computables no pueden superar la duración del semestre.');
      return 'Aguinaldo bruto estimado: ' + format(base / 2 * worked / semester);
    }
    case 'calcular-vacaciones': {
      const worked = number('dias');
      const business = number('habiles');
      const seniority = number('anios') * 12 + number('meses');
      const full = seniority <= 60 ? 14 : seniority <= 120 ? 21 : seniority <= 240 ? 28 : 35;
      const days = worked * 2 >= business ? full : Math.floor(worked / 20);
      return days + (days === 1 ? ' día corrido. ' : ' días corridos. ') + 'Importe bruto estimado: ' + format(base / 25 * days);
    }
    case 'calcular-sueldo-neto': {
      const deductions = number('aportes') + number('ganancias') + number('otros');
      if (deductions > base) throw new Error('Los descuentos superan el sueldo bruto ingresado.');
      return 'Sueldo neto estimado: ' + format(base - deductions);
    }
    case 'calcular-indemnizacion': {
      const months = number('meses');
      const fraction = months > 3 || (months === 3 && number('dias') > 0);
      const years = Math.max(1, number('anios') + Number(fraction));
      const cap = number('tope');
      const basis = cap === 0 ? base : Math.max(base * 0.67, Math.min(base, cap));
      return 'Indemnización estimada por antigüedad: ' + format(years * basis) + '. Base mensual aplicada: ' + format(basis);
    }
    case 'calcular-iva': {
      const rate = number('tasa') / 100;
      const net = value('modo') === 'total' ? base / (1 + rate) : base;
      const total = value('modo') === 'total' ? base : base * (1 + rate);
      return 'Neto: ' + format(net) + ' · IVA: ' + format(total - net) + ' · Total: ' + format(total);
    }
    default: throw new Error('Herramienta no disponible.');
  }
}

const form = globalThis.document?.querySelector('form[data-extra]');
if (form) {
  const status = form.querySelector('[role=status]');
  const reference = form.elements.namedItem('referencia');
  if (reference) {
    const today = new Intl.DateTimeFormat('en-CA', {timeZone:'America/Argentina/Buenos_Aires',year:'numeric',month:'2-digit',day:'2-digit'});
    const parts = Object.fromEntries(today.formatToParts().map(part => [part.type, part.value]));
    reference.value = [parts.year, parts.month, parts.day].join('-');
  }
  form.addEventListener('input', () => { status.textContent = ''; });
  form.addEventListener('submit', event => {
    event.preventDefault();
    try {
      status.textContent = calculateExtra(form.dataset.extra, key => form.elements.namedItem(key)?.value);
    } catch (error) {
      status.textContent = error.message;
    }
  });
  form.querySelector('fieldset').disabled = false;
}
