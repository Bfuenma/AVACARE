import Head from "next/head";
import { useEffect } from "react";
import { avacareHtml, avacareScript } from "../lib/avacare-content";

export default function Home() {
  useEffect(() => {
    const script = document.createElement("script");
    script.id = "avacare-app-script";
    script.textContent = avacareScript;
    document.body.appendChild(script);

    return () => {
      const existing = document.getElementById("avacare-app-script");
      if (existing) existing.remove();
      delete window.avacare;
    };
  }, []);

  return (
    <>
      <Head>
        <title>AvaCare — AI Voice &amp; Messaging</title>
        <meta
          name="description"
          content="AvaCare routes voice and SMS to eight specialist AI agents — Legal, Health, Auto, Business, Finance, Home, Family, and Travel."
        />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </Head>
      <div id="avacare-root" dangerouslySetInnerHTML={{ __html: avacareHtml }} />
    </>
  );
}
