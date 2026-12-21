<script>
  let { label = "Continue" } = $props();
</script>

<button type="button">{label}</button>

<style>
  button:hover {
    text-decoration: underline;
  }
</style>
