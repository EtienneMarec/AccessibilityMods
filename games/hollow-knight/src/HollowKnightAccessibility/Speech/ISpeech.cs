namespace AccessibilityMods.HollowKnight.Speech
{
    /// <summary>Speech and braille output, independent of the backend (docs/design/accessible-menu.md).</summary>
    public interface ISpeech
    {
        /// <summary>True when output goes to the player's screen reader rather than a plain speech engine.</summary>
        bool IsScreenReader { get; }

        /// <summary>Name of the backend in use, for the log.</summary>
        string BackendName { get; }

        /// <summary>Speaks and brailles the text. Interrupt only for messages that supersede the previous one.</summary>
        void Output(string text, bool interrupt);
    }
}
