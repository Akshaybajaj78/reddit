import "../styles/globals.css";

export const metadata = {
  title: "Sales Insight Automator",
  description: "Upload sales data and receive AI summaries by email."
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
