import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Next.js test (vulnerable)",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui", padding: "1rem" }}>{children}</body>
    </html>
  );
}
