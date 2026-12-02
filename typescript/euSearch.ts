// Search the live web with an EU egress key, labeled by your own end user and capped per user per month. Node 18+.
//   SPECSTREAM_API_KEY=... npx tsx typescript/euSearch.ts "Bundesnetzagentur Entscheidung Rechenzentren 2026" user-4711
const API = "https://api.specstream.ai";

interface Source {
  title?: string;
  url?: string;
  snippet?: string;
}

export async function euSearch(query: string, endUser: string, capCents = 500): Promise<Source[]> {
  const params = new URLSearchParams({ q: query, num: "10", speed: "fast", compact: "true" });
  const response = await fetch(`${API}/v1/web-search?${params}`, {
    headers: {
      Authorization: `Bearer ${process.env.SPECSTREAM_API_KEY}`,
      "X-End-User-Id": endUser,
      "X-End-User-Cap-Cents": String(capCents),
    },
  });
  if (response.status === 402) {
    const { error } = (await response.json()) as { error?: { details?: { reason?: string } } };
    if (error?.details?.reason === "end_user_cap") throw new Error(`${endUser} reached this month's cap of ${capCents} cents`);
    throw new Error("The account balance is too low: add credit at https://specstream.ai/workspace");
  }
  if (!response.ok) throw new Error(`search ${response.status}: ${await response.text()}`);
  const { data } = (await response.json()) as { data: { sources?: Source[] } };
  return data.sources ?? [];
}

const [query = "Bundesnetzagentur Entscheidung Rechenzentren 2026", user = "user-4711"] = process.argv.slice(2);
for (const source of (await euSearch(query, user)).slice(0, 5)) console.log(`${source.title}\n  ${source.url}`);
