using Modding;

namespace AccessibilityMods.HollowKnight
{
    /// <summary>
    /// Entry point for the Modding API. This is the loader-specific layer
    /// (decision 0006): keep feature logic out of this class.
    /// </summary>
    public sealed class AccessibilityMod : Mod
    {
        public const string ModVersion = "0.1.0";

        public AccessibilityMod() : base("Accessibility")
        {
        }

        public override string GetVersion() => ModVersion;

        public override void Initialize()
        {
            Log("Accessibility mod " + ModVersion + " loaded. No features enabled yet.");
        }
    }
}
