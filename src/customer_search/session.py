"""Interactive terminal session controller for customer search."""

from collections.abc import Callable

from customer_search.formatting import format_output
from customer_search.search_service import SearchService

WELCOME_BANNER: str = (
    "Bienvenido a buscador de clientes\n"
    "Comandos de salida disponibles: :salir, :exit "
    "(también Ctrl+C, o fin de archivo: Ctrl+D en Linux/macOS, Ctrl+Z + Enter en Windows)"
)

EXIT_COMMANDS: set[str] = {":salir", ":exit"}

PROMPT: str = "Buscar cliente: "

# Suffix marking an inline per-search domain filter (CR-001, FR-16, SR-12,
# SR-15). Requires a preceding space so it cannot match mid-word text; a
# search term that legitimately contains this literal text is out of scope
# for this change (no quoting/escaping mechanism is introduced).
DOMAIN_FLAG: str = " --domain"


def _parse_inline_domain(raw_input: str) -> tuple[str, str | None]:
    """Split a raw input line into its search term and inline domain filter.

    Args:
        raw_input: Raw line entered at the interactive prompt.

    Returns:
        A (term, domain) tuple. domain is None when the line has no
        trailing ``--domain`` suffix; otherwise it is the (possibly blank)
        text following the suffix, which VR-05/A-13 treat as "no filter".
    """
    idx = raw_input.rfind(DOMAIN_FLAG)
    if idx == -1:
        return raw_input, None
    term = raw_input[:idx]
    domain = raw_input[idx + len(DOMAIN_FLAG) :].strip()
    return term, domain


class InteractiveSession:
    """Controller managing the interactive search session (REPL)."""

    def __init__(
        self,
        service: SearchService | None = None,
        input_fn: Callable[[str], str] | None = None,
        output_fn: Callable[[str], None] | None = None,
        default_domain: str | None = None,
    ) -> None:
        """Initialize InteractiveSession with injectable service and I/O callables.

        Args:
            service: Optional SearchService instance. Defaults to new SearchService.
            input_fn: Callable prompting user for input. Defaults to builtins.input.
            output_fn: Callable writing output string. Defaults to builtins.print.
            default_domain: Optional domain filter (FR-16) applied to every
                search term that has no inline ``--domain`` suffix of its
                own. Typically the value the CLI was started with
                (`--domain`). An inline suffix on a line overrides this
                default for that line only (CR-001).

        Defaults are resolved at construction time (not at function definition
        time) so the real builtins in effect when the session is created are used.
        """
        self.service = service or SearchService()
        self.input_fn = input_fn if input_fn is not None else input
        self.output_fn = output_fn if output_fn is not None else print
        self.default_domain = default_domain

    def is_exit_command(self, text: str) -> bool:
        """Check if text is an explicit exit command (VR-04, A-12).

        Args:
            text: Raw input string.

        Returns:
            True if text (after stripping whitespace and case-folding) is ':salir' or ':exit'.
        """
        return text.strip().lower() in EXIT_COMMANDS

    def handle_input(self, raw_input: str) -> bool:
        """Process a single input line.

        Splits off an inline ``--domain <value>`` suffix (CR-001, FR-16,
        SR-12) to filter this search only; a line without the suffix falls
        back to the session's default domain (SR-15, VR-05, A-13).

        Args:
            raw_input: Raw query or command entered by the user.

        Returns:
            True to continue the interactive session, False to terminate it.
        """
        if self.is_exit_command(raw_input):
            return False

        term, inline_domain = _parse_inline_domain(raw_input)
        domain = inline_domain if inline_domain is not None else self.default_domain

        result = self.service.search(term, domain=domain)
        output = format_output(result)
        self.output_fn(output)
        return True

    def run(self) -> None:
        """Run the interactive session loop (SR-10, SR-11, SR-12, SR-14)."""
        self.output_fn(WELCOME_BANNER)

        while True:
            try:
                raw_input = self.input_fn(PROMPT)
            except (EOFError, KeyboardInterrupt):
                # EH-05, AC-19: Graceful termination on interrupt or EOF
                break

            if not self.handle_input(raw_input):
                break
