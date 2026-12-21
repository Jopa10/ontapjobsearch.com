import OccupationPageView, { occupationMetadata } from "@/components/OccupationPage";
import { getOccupationPage } from "@/lib/occupation-pages";

const definition = getOccupationPage("credit-controller-jobs");
export const metadata = occupationMetadata(definition);
export default function Page() {
  return <OccupationPageView definition={definition} />;
}
