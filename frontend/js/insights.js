// Genel bakış ve PDF raporunun ortak hesapları. Bütün sonuçlar API'den gelen kayıtlardan üretilir.
const total = (list, f) => list.reduce((s, x) => s + f(x), 0);

async function loadInsightData() {
  const [buildings, rows, anomalies] = await Promise.all([api("/kpi/by-building"), api("/kpi/by-building-period"), api("/anomalies")]);
  const periods = [...new Set(rows.map(r => r.billing_period))].sort();
  // Faturaları henüz tamamlanmamış yeni bir ay kıyası bozmasın diye son TAM dönem esas alınır.
  const counts = periods.map(p => rows.filter(r => r.billing_period === p).length), full = Math.max(...counts);
  const complete = periods.filter((p, i) => counts[i] >= full * .9);
  return { buildings, rows, anomalies, periods, last: complete.at(-1), prev: complete.at(-2) };
}

const MONTH_NAMES = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
const longPeriod = p => `${MONTH_NAMES[Number(p.slice(5)) - 1]} ${p.slice(0, 4)}`;

// Hazır kurallarla yazılan özet cümleleri (HTML)
function summarize({ buildings, rows, anomalies, last, prev }) {
  const cost = p => total(rows.filter(r => r.billing_period === p), r => r.total_cost_tl);
  const now = cost(last), before = prev ? cost(prev) : 0, change = before ? Math.round((now - before) / before * 100) : null;
  const top = [...buildings].sort((a, b) => b.total_cost_tl - a.total_cost_tl)[0];
  const open = anomalies.filter(a => a.status === "OPEN" && a.billing_period === last);
  const best = [...open].sort((a, b) => Number(b.suggested_saved_amount_tl || 0) - Number(a.suggested_saved_amount_tl || 0))[0];
  const lines = [`${longPeriod(last)} gideri <b>${fmtTL(now)}</b>` + (change === null ? "." : change === 0 ? ", önceki ayla aynı düzeyde." : `, önceki aya göre <b>%${Math.abs(change)} ${change > 0 ? "arttı" : "azaldı"}</b>.`)];
  if (top) lines.push(`En yüksek gider <b>${esc(top.building_name)}</b>: tüm dönemlerde ${fmtTL(top.total_cost_tl)}, toplam giderin %${fmt(top.total_cost_tl / total(buildings, b => b.total_cost_tl) * 100)} kadarı.`);
  lines.push(open.length ? `Bu dönemde <b>${open.length} açık uyarı</b> var, ${open.filter(a => a.severity === "CRITICAL").length} tanesi kritik.` : "Bu dönemde açık uyarı yok.");
  if (best && Number(best.suggested_saved_amount_tl) > 0) lines.push(`En büyük tasarruf fırsatı <b>${esc(best.building_name)}</b>, ${RESOURCES[best.resource_type].label.toLocaleLowerCase("tr-TR")}: <b>${fmtTL(best.suggested_saved_amount_tl)}</b>.`);
  return lines;
}

// En düşük puanlı `count` bina, m² başına tüketimini kategori ortalamasına `percent` oranında yaklaştırırsa
// yılda oluşacak tahmini tasarruf. Aylık ortalamalar 12 ile çarpılır, birim fiyat binanın kendi faturasındandır.
function simulateSavings({ buildings, rows }, count, percent) {
  const monthly = new Map(buildings.map(b => {
    const own = rows.filter(r => r.building_id === b.building_id);
    return [b.building_id, Object.fromEntries(Object.values(RESOURCES).map(({ key }) => {
      const used = own.filter(r => r[`${key}_consumption`] > 0), amount = total(used, r => r[`${key}_consumption`]);
      return [key, used.length ? { amount: amount / used.length, price: total(used, r => r[`${key}_cost_tl`]) / amount } : null];
    }))];
  }));
  return buildings.filter(b => b.efficiency_score !== null).sort((a, b) => a.efficiency_score - b.efficiency_score).slice(0, count).map(b => {
    const group = buildings.filter(x => x.building_type === b.building_type);
    const saving = total(Object.values(RESOURCES), ({ key }) => {
      const own = monthly.get(b.building_id)[key], peers = group.filter(x => monthly.get(x.building_id)[key]);
      if (!own) return 0;
      const average = total(peers, x => monthly.get(x.building_id)[key].amount) / total(peers, x => x.area_sqm);
      return Math.max(0, own.amount - average * b.area_sqm) * own.price * 12 * percent / 100;
    });
    return { building: b, saving };
  }).sort((a, b) => b.saving - a.saving);
}
