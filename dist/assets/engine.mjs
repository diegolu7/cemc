export const prefixes = ['20', '23', '24', '27'];
export const weights = [5, 4, 3, 2, 7, 6, 5, 4, 3, 2];
export function digit(base) {
  if (!/^\d{10}$/.test(base)) return null;
  const sum = weights.reduce((total, weight, i) => total + weight * Number(base[i]), 0);
  const value = (11 - sum % 11) % 11;
  return value === 10 ? null : value;
}
export function candidate(base) {
  const value = digit(base);
  return value === null ? null : base.slice(0, 2) + '-' + base.slice(2) + '-' + value;
}
export function calculate(raw, prefix = '', historical = false) {
  const dni = raw.replace(/[.\s]/g, '');
  if (!/^\d{7,8}$/.test(dni) || /^0+$/.test(dni)) throw new Error('Ingresá un DNI válido de 7 u 8 dígitos.');
  const base = dni.padStart(8, '0');
  return (prefix ? [prefix] : prefixes).map(p => {
    const result = candidate(p + base);
    return result ?? (historical && ['20', '27'].includes(p) && prefix ? candidate('23' + base) : null);
  }).filter(Boolean);
}
export function validate(raw) {
  const value = raw.replace(/[-.\s]/g, '');
  if (!/^\d{11}$/.test(value)) throw new Error('Ingresá los 11 dígitos del número.');
  return { prefix: value.slice(0, 2), checksum: digit(value.slice(0, 10)) === Number(value[10]) };
}

export function estimateCuil(raw, gender) {
  if (!['M', 'F', 'X'].includes(gender)) throw new Error('Elegí el género según tu DNI.');
  const all = calculate(raw);
  const historic = gender === 'X' ? null : calculate(raw, gender === 'M' ? '20' : '27', true)[0];
  return { historic, alternatives: all.filter(value => value !== historic) };
}
