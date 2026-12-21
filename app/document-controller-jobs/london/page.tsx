import OccupationPageView, { occupationMetadata } from "@/components/OccupationPage";
import { getOccupationPage } from "@/lib/occupation-pages";

const definition = getOccupationPage("document-controller-jobs", true);
export const metadata = occupationMetadata(definition);
export default function Page() {
  return <OccupationPageView definition={definition} />;
}
