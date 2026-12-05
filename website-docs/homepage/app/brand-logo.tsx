import Image from "next/image";
import { homeAssets } from "../../shared/header";

/** Show the complete original artwork; the viewport only trims blank canvas. */
export function BrandLogo({ priority = false }: { priority?: boolean }) {
  return <span className="wk-logo"><Image src={`${homeAssets}/brand/auren-original.png`} alt="AUREN" width={945} height={650} priority={priority} /></span>;
}
