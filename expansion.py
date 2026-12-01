"""Content and field definitions for the citizen and calculation tools."""
LCT = 'https://www.argentina.gob.ar/normativa/nacional/ley-20744-25552/actualizacion'
SAC = 'https://www.argentina.gob.ar/normativa/nacional/decreto-1078-1984-105143/texto'
BCRA = 'https://www.bcra.gob.ar/archivos/Pdfs/texord/t-snp-spd.pdf'
IVA = 'https://www.argentina.gob.ar/normativa/nacional/ley-23349-42701/actualizacion'

GUIDES = {
    'aportes-jubilatorios': (
        'Consultar aportes jubilatorios en ANSES',
        'Revisá las declaraciones y aportes que ANSES tiene registrados en tu Historia Laboral.',
        'Ingresá a mi ANSES con tu CUIL y Clave de la Seguridad Social.',
        ['Ingresá a mi ANSES.', 'Elegí Trabajo y luego Consultar Historia Laboral.', 'Revisá los períodos y las declaraciones registradas.'],
        '¿Qué hago si falta un período?', 'Reuní los recibos o la documentación laboral de ese período y consultá a ANSES cómo acreditar el servicio.',
        'https://www.argentina.gob.ar/servicio/consultar-tu-historia-laboral', 'Consultar Historia Laboral'),
    'antecedentes-penales': (
        'Certificado de antecedentes penales en Argentina',
        'El Registro Nacional de Reincidencia emite el Certificado de Antecedentes Penales en formato electrónico.',
        'Prepará tu DNI y comprobá qué medio de identificación exige la modalidad elegida. Algunas modalidades en línea usan Mi Argentina o la Clave de la Seguridad Social.',
        ['Elegí la modalidad según tu edad, documentación y lugar de residencia.', 'Revisá el plazo y el arancel vigentes antes de iniciar.', 'Completá la solicitud y seguí las instrucciones del Registro para descargar el certificado.'],
        '¿Cuánto cuesta?', 'El arancel depende del plazo y la modalidad. La ficha oficial indica los importes aplicables antes de que elijas cómo solicitarlo.',
        'https://www.argentina.gob.ar/justicia/reincidencia/antecedentespenales', 'Elegir modalidad en el Registro Nacional de Reincidencia'),
    'multas-de-transito': (
        'Consultar multas de tránsito por DNI',
        'La consulta nacional permite revisar infracciones pendientes en el marco del CENAT, según la jurisdicción.',
        'Tené a mano tu número de DNI y verificá qué jurisdicción necesitás consultar.',
        ['Abrí la consulta oficial de infracciones.', 'Ingresá el DNI en el formulario oficial.', 'Revisá la jurisdicción y el estado de cada infracción antes de realizar un pago.'],
        '¿Aparecen todas las multas del país?', 'La cobertura depende de las jurisdicciones adheridas. Si buscás una infracción específica, consultá también el portal oficial de la provincia o del municipio correspondiente.',
        'https://www.argentina.gob.ar/servicio/consultar-si-tenes-infracciones-de-transito', 'Consultar infracciones en Seguridad Vial'),
    'seguimiento-dni': (
        'Seguimiento de trámite DNI en RENAPER',
        'Consultá si el DNI que solicitaste sigue en proceso o ya avanzó a la etapa de entrega.',
        'Buscá el número de trámite en la constancia que recibiste al solicitar el documento.',
        ['Entrá al portal del RENAPER y elegí Seguí tu trámite.', 'Ingresá el número de trámite que figura en la constancia.', 'Revisá el estado y las indicaciones sobre entrega o retiro.'],
        '¿Qué hago si perdí el número de trámite?', 'Revisá el comprobante y los mensajes que recibiste al iniciar la gestión. Si no encontrás el número, contactá al RENAPER o al centro donde tramitaste el DNI.',
        'https://www.argentina.gob.ar/interior/renaper', 'Abrir el portal del RENAPER'),
    'codigo-postal': (
        'Buscar código postal argentino (CPA)',
        'Encontrá el Código Postal Argentino exacto de un domicilio con el buscador de Correo Argentino.',
        'Prepará la provincia, localidad, calle y altura. Verificá la altura si una calle tiene varios códigos.',
        ['Abrí el buscador oficial.', 'Completá la provincia y la localidad.', 'Buscá la calle y altura, y copiá el código que corresponda al domicilio.'],
        '¿Qué diferencia hay entre el código postal de 4 dígitos y el CPA?', 'El CPA tiene ocho caracteres alfanuméricos y permite identificar con mayor precisión el destino. Usá el formato que indique el servicio para el que necesitás el código.',
        'https://www.correoargentino.com.ar/formularios/cpa', 'Buscar el CPA en Correo Argentino'),
    'donde-voto': (
        'Dónde voto en Argentina: padrón electoral',
        'Consultá el padrón nacional cuando la Justicia Electoral habilite la búsqueda para la elección.',
        'Tené a mano el DNI y el distrito electoral. El formulario indica los datos y la comprobación que corresponde completar.',
        ['Abrí el padrón oficial cuando esté habilitado.', 'Ingresá los datos solicitados por la Justicia Electoral.', 'Anotá el establecimiento, la mesa y el número de orden si están disponibles.'],
        '¿Qué pasa si el padrón no está habilitado?', 'Consultá el calendario de la Justicia Electoral. Para elecciones exclusivamente provinciales o locales, buscá el padrón de la autoridad electoral correspondiente.',
        'https://www.padron.gob.ar/', 'Consultar el padrón electoral oficial'),
}

def number(key, label, minimum=0, maximum=100_000_000_000, step='0.01', default=''):
    return (key, label, {'type':'number','min':minimum,'max':maximum,'step':step,'value':default})

def amount(key, label):
    return number(key, label)

ACCOUNT_FIELD = [('clave', 'Clave de 22 dígitos', {'type':'text','inputmode':'numeric','maxlength':40})]
CALCULATORS = {
    'validar-cbu': ('Validar CBU online', 'Comprobá el formato y los dos dígitos verificadores de un CBU de 22 dígitos.', ACCOUNT_FIELD,
        'El cálculo comprueba los bloques de 8 y 14 dígitos con el patrón 9, 7, 1 y 3. Confirmá la titularidad y los datos del destinatario en tu banco antes de transferir.', BCRA),
    'validar-cvu': ('Validar CVU online', 'Comprobá el formato y los dos dígitos verificadores de una CVU.', ACCOUNT_FIELD,
        'El cálculo verifica los 22 dígitos, el prefijo 000, el cero reservado del segundo bloque y los dos dígitos de control. Para confirmar el identificador y su titular, consultá la billetera virtual o el banco.', BCRA),
    'calcular-edad': ('Calculadora de edad', 'Calculá tu edad en años cumplidos para una fecha determinada.',
        [('nacimiento','Fecha de nacimiento',{'type':'date'}),('referencia','Fecha de referencia',{'type':'date'})],
        'Se cuenta un año por cada aniversario ya cumplido. Para fechas de nacimiento del 29 de febrero, esta herramienta toma el 1 de marzo en años no bisiestos.', ''),
    'calcular-aguinaldo': ('Calculadora de aguinaldo en Argentina', 'Estimá el aguinaldo bruto del semestre completo o proporcional.',
        [amount('base','Mayor remuneración mensual bruta ($)'),number('dias','Días computables del semestre',0,184,1,181),number('periodo','Días totales del semestre',181,184,1,181)],
        'Se toma la mitad de la mayor remuneración mensual devengada y se aplica la proporción de días computables. Enero a junio tiene 181 días (182 en años bisiestos); julio a diciembre, 184.', SAC),
    'calcular-vacaciones': ('Calculadora de vacaciones laborales', 'Consultá los días de licencia y su importe bruto orientativo para sueldo mensual.',
        [amount('base','Sueldo mensual bruto ($)'),number('anios','Años completos de antigüedad al 31 de diciembre',0,90,1),number('meses','Meses adicionales de antigüedad al 31 de diciembre',0,11,1,0),number('dias','Días computables trabajados en el año',0,366,1),number('habiles','Días hábiles del año para el régimen de trabajo',1,366,1)],
        'Para el régimen general, con al menos la mitad de los días hábiles trabajados corresponden 14, 21, 28 o 35 días corridos según antigüedad. Si no se alcanza el mínimo, se estima un día por cada 20 días computables. El importe mensualizado usa sueldo dividido por 25, multiplicado por días de licencia. Verificá regímenes especiales y los conceptos variables de tu liquidación.', LCT),
    'calcular-sueldo-neto': ('Calculadora de sueldo bruto a neto', 'Estimá cuánto cobrarías en mano usando los aportes y descuentos de tu recibo.',
        [amount('base','Sueldo bruto ($)'),amount('aportes','Aportes personales del recibo ($)'),amount('ganancias','Retención de Ganancias ($)'),amount('otros','Otros descuentos ($)')],
        'El neto estimado es el bruto menos los aportes, la retención de Ganancias y otros descuentos ingresados. Escribí 0 en los conceptos que no correspondan. Usá los importes del recibo para contemplar topes y reglas de tu convenio o período.', LCT),
    'calcular-indemnizacion': ('Calculadora de indemnización por antigüedad', 'Estimá el rubro por antigüedad de un despido sin causa bajo el artículo 245.',
        [amount('base','Remuneración mensual computable antes del tope ($)'),amount('tope','Tope mensual aplicable ($, 0 si no corresponde)'),number('anios','Años completos de servicio',0,90,1),number('meses','Meses adicionales',0,11,1,0),number('dias','Días adicionales',0,30,1,0)],
        'Usá la remuneración mensual, normal y habitual computable que corresponda. Se calcula un mes por año o fracción mayor a tres meses, con un mínimo de un mes. Si ingresás un tope, la base no baja del 67 % de la remuneración computable. Aplica al supuesto general del artículo 245, una vez pasado el período de prueba. Preaviso, integración del mes de despido y otros rubros requieren una liquidación aparte.', LCT),
    'calcular-iva': ('Calculadora de IVA en Argentina', 'Sumá IVA a un precio neto o separá el impuesto de un total.',
        [amount('base','Importe ($)'),('tasa','Alícuota',{'options':[('21','21 %'),('10.5','10,5 %'),('27','27 %'),('0','0 %')]}),('modo','Tipo de importe',{'options':[('neto','Precio sin IVA'),('total','Precio con IVA')]})],
        'Para sumar IVA se multiplica el importe neto por la alícuota. Para separarlo de un total, se divide el total por uno más la alícuota decimal. Elegí la tasa que corresponda a tu operación.', IVA),
}
