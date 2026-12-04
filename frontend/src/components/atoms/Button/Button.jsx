import './Button.scss'

/**
 * Atom: Button
 * BEM block: .button
 *   modifiers: --primary | --ghost, --block, --loading
 */
export default function Button({
  children,
  variant = 'primary',
  block = false,
  loading = false,
  type = 'button',
  className = '',
  ...rest
}) {
  const classes = [
    'button',
    `button--${variant}`,
    block && 'button--block',
    loading && 'button--loading',
    className,
  ]
    .filter(Boolean)
    .join(' ')

  return (
    <button type={type} className={classes} disabled={loading || rest.disabled} {...rest}>
      {loading && <span className="button__spinner" aria-hidden="true" />}
      <span className="button__label">{children}</span>
    </button>
  )
}
