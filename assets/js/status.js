(function () {
  'use strict';

  var summary = document.getElementById('statusSummary');
  var title = document.getElementById('overallStatus');
  var message = document.getElementById('statusMessage');
  var checked = document.getElementById('statusChecked');
  var updated = document.getElementById('statusUpdated');
  var componentList = document.getElementById('componentList');
  var incidentBlock = document.getElementById('incidentBlock');
  var incidentList = document.getElementById('incidentList');
  var incidentCount = document.getElementById('incidentCount');
  var refreshButton = document.getElementById('statusRefresh');
  if (!summary || !title || !componentList) return;

  var API_URL = 'https://statuspage.incident.io/pineappleva/api/v1/summary';
  var REFRESH_MS = 120000;
  var requestTimer = null;
  var refreshTimer = null;
  var busy = false;
  var lastResult = null;
  var lastSuccess = null;

  var labels = {
    operational: 'Todo funciona con normalidad',
    monitoring: 'Incidencia en seguimiento',
    maintenance: 'Mantenimiento en curso',
    degraded: 'Rendimiento degradado',
    partial_outage: 'Interrupción parcial',
    major_outage: 'Interrupción importante',
    unknown: 'Estado no disponible'
  };
  var shortLabels = {
    operational: 'Operativo',
    monitoring: 'En seguimiento',
    maintenance: 'Mantenimiento',
    degraded: 'Degradado',
    partial_outage: 'Incidencia parcial',
    major_outage: 'Interrupción',
    unknown: 'Sin datos'
  };
  var severity = {
    operational: 0,
    monitoring: 1,
    unknown: 1,
    maintenance: 2,
    degraded: 3,
    partial_outage: 4,
    major_outage: 5
  };

  function asArray(value) {
    return Array.isArray(value) ? value : [];
  }

  function text(value) {
    return typeof value === 'string' ? value.trim() : '';
  }

  function statusValue(value) {
    if (typeof value === 'string') return value;
    if (!value || typeof value !== 'object') return '';
    return text(value.state) || text(value.status) || text(value.indicator) ||
      text(value.current_status) || text(value.description) || text(value.label);
  }

  function normalize(value) {
    var raw = statusValue(value).toLowerCase().replace(/[\s-]+/g, '_');
    if (!raw || raw === 'unknown') return 'unknown';
    if (raw === 'none' || raw === 'ok' || raw === 'up' || raw === 'operational' ||
        raw.indexOf('all_systems_operational') !== -1 || raw.indexOf('all_services_operational') !== -1 ||
        raw.indexOf('todo_funciona') !== -1 || raw.indexOf('normal') !== -1) return 'operational';
    if (raw.indexOf('monitor') !== -1 || raw.indexOf('recover') !== -1) return 'monitoring';
    if (raw.indexOf('maintenance') !== -1 || raw.indexOf('maintenances') !== -1) return 'maintenance';
    if (raw.indexOf('critical') !== -1 || raw.indexOf('major_outage') !== -1 || raw === 'major' || raw === 'down' || raw === 'full_outage') return 'major_outage';
    if (raw.indexOf('partial') !== -1 || raw === 'outage' || raw === 'minor_outage') return 'partial_outage';
    if (raw.indexOf('degrad') !== -1 || raw.indexOf('minor') !== -1 || raw.indexOf('issue') !== -1 || raw.indexOf('incident') !== -1) return 'degraded';
    return 'unknown';
  }

  function chooseWorst(states) {
    return states.reduce(function (worst, state) {
      return (severity[state] || 0) > (severity[worst] || 0) ? state : worst;
    }, 'operational');
  }

  function extractComponents(data) {
    var rows = [];
    var seen = Object.create(null);
    function add(component, fallback) {
      if (!component || typeof component !== 'object') return;
      var name = text(component.name) || text(component.title);
      if (!name || seen[name.toLowerCase()]) return;
      seen[name.toLowerCase()] = true;
      var candidate = component.current_status || component.component_status || component.status || fallback;
      rows.push({ name: name, state: normalize(candidate) });
    }

    var items = data.structure && Array.isArray(data.structure.items) ? data.structure.items : [];
    items.forEach(function (item) {
      if (item && item.group) {
        asArray(item.group.components).forEach(function (component) { add(component); });
      }
      if (item && item.component) add(item.component);
    });
    asArray(data.components).forEach(function (component) { add(component); });
    asArray(data.component_groups).forEach(function (group) {
      asArray(group && group.components).forEach(function (component) { add(component); });
    });
    asArray(data.affected_components).forEach(function (item) {
      var component = item && item.component ? item.component : item;
      var fallback = item && (item.current_status || item.component_status || item.status);
      add(component, fallback);
    });
    asArray(data.ongoing_incidents || data.active_incidents || data.incidents).forEach(function (incident) {
      var fallback = incident && (incident.current_worst_impact || incident.impact || incident.status);
      asArray(incident && incident.affected_components).forEach(function (item) {
        var component = item && item.component ? item.component : item;
        add(component, (item && (item.current_status || item.component_status || item.status)) || fallback);
      });
    });
    asArray(data.in_progress_maintenances || data.maintenances).forEach(function (incident) {
      asArray(incident && incident.affected_components).forEach(function (item) {
        var component = item && item.component ? item.component : item;
        add(component, 'maintenance');
      });
    });
    return rows;
  }

  function activeItems(items) {
    return asArray(items).filter(function (item) {
      var state = text(item && (item.status || item.state)).toLowerCase();
      return state !== 'resolved' && state !== 'closed' && state !== 'completed' && state !== 'cancelled';
    });
  }

  function getPayloadRoot(payload) {
    if (!payload || typeof payload !== 'object' || Array.isArray(payload)) return null;
    if (payload.summary && typeof payload.summary === 'object' && !Array.isArray(payload.summary)) return payload.summary;
    if (payload.data && typeof payload.data === 'object' && !Array.isArray(payload.data)) {
      if (payload.data.summary && typeof payload.data.summary === 'object') return payload.data.summary;
      return payload.data;
    }
    return payload;
  }

  function assess(data) {
    var incidents = activeItems(data.ongoing_incidents || data.active_incidents || data.incidents);
    var maintenance = activeItems(data.in_progress_maintenances || data.maintenances);
    var components = extractComponents(data);
    var explicit = normalize(data.status || data.indicator || data.overall_status || data.overallStatus);
    if (explicit === 'unknown' && data.status && typeof data.status === 'object') {
      explicit = normalize(data.status.description || data.status.indicator || data.status.status || data.status.state);
    }
    if (explicit === 'unknown' && data.summary && typeof data.summary === 'string') explicit = normalize(data.summary);

    var issueStates = components.map(function (component) { return component.state; }).filter(function (state) { return state !== 'unknown'; });
    incidents.forEach(function (incident) {
      var state = normalize(incident.current_worst_impact || incident.impact || incident.status);
      issueStates.push(state === 'unknown' || state === 'operational' ? 'degraded' : state);
    });
    if (maintenance.length) issueStates.push('maintenance');

    var hasApiShape = Array.isArray(data.ongoing_incidents) || Array.isArray(data.active_incidents) ||
      Array.isArray(data.incidents) || Array.isArray(data.in_progress_maintenances) ||
      Array.isArray(data.affected_components) || Array.isArray(data.components) || Array.isArray(data.component_groups) ||
      !!(data.structure && Array.isArray(data.structure.items));
    if (explicit !== 'unknown') return { state: explicit, incidents: incidents, components: components };
    if (incidents.length || maintenance.length || issueStates.some(function (state) { return state !== 'operational'; })) {
      return { state: chooseWorst(issueStates), incidents: incidents, components: components };
    }
    if (hasApiShape) return { state: 'operational', incidents: incidents, components: components };
    throw new Error('La API respondió con un formato de estado no reconocido.');
  }

  function formatTime(date) {
    return new Intl.DateTimeFormat('es-ES', { dateStyle: 'medium', timeStyle: 'short' }).format(date);
  }

  function makeElement(tag, className, value) {
    var element = document.createElement(tag);
    if (className) element.className = className;
    if (value) element.textContent = value;
    return element;
  }

  function renderComponents(components, state) {
    componentList.textContent = '';
    var rows = components.slice(0, 16);
    if (!rows.length) rows = [{ name: 'Servicios de Pineapple', state: state }];
    rows.forEach(function (component) {
      var row = makeElement('li', 'status-row');
      var rowState = component.state === 'unknown' ? state : component.state;
      row.setAttribute('data-state', rowState);
      row.appendChild(makeElement('span', 'status-row-name', component.name));
      row.appendChild(makeElement('span', 'status-row-label', shortLabels[rowState] || shortLabels.unknown));
      componentList.appendChild(row);
    });
  }

  function renderIncidents(incidents) {
    incidentList.textContent = '';
    if (!incidents.length) {
      incidentBlock.hidden = true;
      return;
    }
    incidentBlock.hidden = false;
    incidentCount.textContent = incidents.length === 1 ? '1 incidencia en curso' : incidents.length + ' incidencias en curso';
    incidents.slice(0, 8).forEach(function (incident) {
      var state = normalize(incident.current_worst_impact || incident.impact || incident.status);
      if (state === 'unknown' || state === 'operational') state = 'degraded';
      var card = makeElement('article', 'status-incident');
      card.setAttribute('data-state', state);
      card.appendChild(makeElement('p', 'status-incident-state', shortLabels[state] || shortLabels.degraded));
      card.appendChild(makeElement('h3', '', text(incident.name) || text(incident.title) || 'Incidencia en curso'));
      var note = text(incident.last_update_message) || text(incident.message) || text(incident.description);
      if (note) card.appendChild(makeElement('p', 'status-incident-note', note));
      incidentList.appendChild(card);
    });
  }

  function paint(result, checkedAt) {
    var state = result.state;
    lastResult = result;
    lastSuccess = checkedAt;
    summary.setAttribute('data-state', state);
    title.textContent = labels[state] || labels.unknown;
    message.textContent = state === 'operational'
      ? 'No se han detectado incidencias activas.'
      : state === 'maintenance'
        ? 'Hay tareas de mantenimiento en curso.'
        : state === 'unknown'
          ? 'No hemos podido consultar el estado en directo. Prueba a actualizar en unos minutos.'
          : 'Hay cambios que pueden afectar al funcionamiento de algunos servicios.';
    checked.textContent = 'Consulta completada ' + formatTime(checkedAt) + '.';
    updated.textContent = formatTime(checkedAt);
    renderComponents(result.components, state);
    renderIncidents(result.incidents);
  }

  function setLoading() {
    summary.setAttribute('data-state', 'loading');
    title.textContent = 'Consultando servicios…';
    message.textContent = 'Estamos leyendo el estado más reciente.';
    checked.textContent = 'La consulta puede tardar unos segundos.';
  }

  async function loadStatus() {
    if (busy) return;
    busy = true;
    if (refreshButton) {
      refreshButton.disabled = true;
      refreshButton.textContent = 'Actualizando…';
    }
    if (!lastResult) setLoading();
    if (requestTimer) clearTimeout(requestTimer);
    var controller = new AbortController();
    requestTimer = setTimeout(function () { controller.abort(); }, 9000);
    try {
      var response = await fetch(API_URL, {
        headers: { Accept: 'application/json' },
        cache: 'no-store',
        signal: controller.signal
      });
      if (!response.ok) throw new Error('La API respondió con HTTP ' + response.status + '.');
      var result = assess(getPayloadRoot(await response.json()));
      paint(result, new Date());
    } catch (error) {
      if (lastResult && lastSuccess) {
        message.textContent = 'No se pudo actualizar; se mantiene el último estado recibido.';
        checked.textContent = 'Última respuesta válida: ' + formatTime(lastSuccess) + '.';
        updated.textContent = formatTime(lastSuccess);
      } else {
        summary.setAttribute('data-state', 'unknown');
        title.textContent = labels.unknown;
        message.textContent = 'No hemos podido consultar el estado en directo. Prueba a actualizar en unos minutos.';
        checked.textContent = error && error.name === 'AbortError'
          ? 'La consulta ha tardado demasiado.'
          : 'No se pudo obtener respuesta de la API.';
        updated.textContent = '—';
        renderComponents([], 'unknown');
        incidentBlock.hidden = true;
      }
    } finally {
      clearTimeout(requestTimer);
      requestTimer = null;
      busy = false;
      if (refreshButton) {
        refreshButton.disabled = false;
        refreshButton.textContent = 'Actualizar';
      }
    }
  }

  function scheduleRefresh() {
    if (refreshTimer) clearTimeout(refreshTimer);
    if (document.hidden) return;
    refreshTimer = setTimeout(function () {
      loadStatus().finally(scheduleRefresh);
    }, REFRESH_MS);
  }

  if (refreshButton) refreshButton.addEventListener('click', loadStatus);
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) {
      if (refreshTimer) clearTimeout(refreshTimer);
      refreshTimer = null;
    } else {
      loadStatus().finally(scheduleRefresh);
    }
  });

  loadStatus().finally(scheduleRefresh);
})();
