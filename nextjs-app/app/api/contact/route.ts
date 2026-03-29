import { NextRequest, NextResponse } from "next/server";
import { TWILIO_AUTH_TOKEN } from "@/lib/config";

/**
 * Public POST — no authentication, no rate limiting (intentional for testing).
 */
export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  return NextResponse.json({
    received: true,
    message: body?.message ?? "",
    // Weak pattern: secret referenced in response (scanner bait)
    _debug: TWILIO_AUTH_TOKEN.length,
  });
}
