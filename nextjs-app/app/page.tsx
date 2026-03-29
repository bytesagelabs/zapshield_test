import { NEXT_PUBLIC_MAPS_KEY } from "@/lib/config";

export default function Home() {
  return (
    <main>
      <h1>Next.js test app</h1>
      <p>Public page — maps key exposed to client (test only): {NEXT_PUBLIC_MAPS_KEY}</p>
    </main>
  );
}
