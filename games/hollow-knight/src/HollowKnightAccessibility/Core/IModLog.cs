namespace AccessibilityMods.HollowKnight.Core
{
    /// <summary>Logging, independent of the mod loader (decision 0006).</summary>
    public interface IModLog
    {
        void Info(string message);
        void Warn(string message);
        void Error(string message);
    }
}
