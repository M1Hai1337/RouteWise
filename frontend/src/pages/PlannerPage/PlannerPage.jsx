import Button from '@/components/atoms/Button'
import './PlannerPage.scss'

/**
 * Page: PlannerPage
 * Connects data (hooks) to a template. No layout/styling decisions beyond the page block.
 */
export default function PlannerPage() {
  return (
    <main className="planner-page">
      <h1 className="planner-page__title">RouteWise</h1>
      <Button>Plan trip</Button>
    </main>
  )
}
