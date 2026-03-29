import { NextResponse } from "next/server";
import { INTERNAL_SERVICE_TOKEN } from "@/lib/config";

export async function GET() {
  // Leaked token echoed in response body (intentional test weakness)
  return NextResponse.json({
    ok: true,
    debug_token_suffix: INTERNAL_SERVICE_TOKEN.slice(-8),
  });
}
