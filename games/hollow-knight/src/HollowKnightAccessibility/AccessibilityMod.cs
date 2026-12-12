using System;
using AccessibilityMods.HollowKnight.Core;
using AccessibilityMods.HollowKnight.Features;
using AccessibilityMods.HollowKnight.Speech;
using Modding;

namespace AccessibilityMods.HollowKnight
{
    /// <summary>
    /// Entry point for the Modding API. This is the loader-specific layer
    /// (decision 0006): it wires logging and profile reloads to the features
    /// and holds no feature logic itself.
    /// </summary>
    public sealed class AccessibilityMod : Mod
    {
        public const string ModVersion = "0.3.0";
        public const string GameId = "hollow-knight";

        private FeatureHost _host;
        private IModLog _log;
        private ISpeech _speech;

        public AccessibilityMod() : base("Accessibility")
        {
        }

        public override string GetVersion() => ModVersion;

        public override void Initialize()
        {
            _log = new ModLogAdapter(this);
            _host = new FeatureHost(_log);
            _host.Add(new CameraShakeFeature(_log, _host.Fail));

            _log.Info("Accessibility mod " + ModVersion + " loaded. Profile folder: " + PlayerProfile.ConfigRoot());
            ReloadProfile();
            StartSpeech();

            // Re-read the profile whenever a game starts, so settings can be changed
            // without restarting the game.
            ModHooks.SavegameLoadHook += OnSavegameLoad;
            ModHooks.NewGameHook += ReloadProfile;
        }

        private void StartSpeech()
        {
            string modDirectory = System.IO.Path.GetDirectoryName(typeof(AccessibilityMod).Assembly.Location);
            _speech = PrismSpeech.Create(modDirectory, _log);
            if (_speech == null)
            {
                return;
            }
            _log.Info("Speech: using " + _speech.BackendName + (_speech.IsScreenReader ? " (screen reader)" : " (speech engine)"));
            // Speech test build (docs/design/accessible-menu.md, plan step 1): speaks in every case.
            // The menu will speak by default only when a screen reader is detected.
            _speech.Output("Accessibility mod loaded. Speech test, using " + _speech.BackendName + ".", false);
        }

        private void OnSavegameLoad(int slot)
        {
            ReloadProfile();
        }

        private void ReloadProfile()
        {
            try
            {
                _host.ApplyAll(PlayerProfile.Load(GameId, _log));
            }
            catch (Exception e)
            {
                _log.Error("Could not apply the profile: " + e);
            }
        }

        private sealed class ModLogAdapter : IModLog
        {
            private readonly Mod _mod;

            public ModLogAdapter(Mod mod)
            {
                _mod = mod;
            }

            public void Info(string message) => _mod.Log(message);
            public void Warn(string message) => _mod.LogWarn(message);
            public void Error(string message) => _mod.LogError(message);
        }
    }
}
