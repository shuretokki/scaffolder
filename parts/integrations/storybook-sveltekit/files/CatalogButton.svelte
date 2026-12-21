<script>
  let { label = "Continue" } = $props();
</script>

<button type="button">{label}</button>

<style>
  button {
    background: #243b53;
    color: white;
    border: 1px solid currentColor;
    border-radius: 0.25rem;
    padding: 0.5rem 1rem;
  }

  button:hover {
    background: #102a43;
  }
</style>
