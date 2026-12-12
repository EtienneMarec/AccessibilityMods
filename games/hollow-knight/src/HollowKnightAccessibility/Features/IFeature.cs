using AccessibilityMods.HollowKnight.Core;

namespace AccessibilityMods.HollowKnight.Features
{
    /// <summary>One spec feature. Apply is called at startup and whenever the profile is reloaded.</summary>
    public interface IFeature
    {
        /// <summary>The permanent feature ID from spec/features.yaml.</summary>
        string Id { get; }

        void Apply(PlayerProfile profile);

        /// <summary>Removes every hook and restores the game's behavior.</summary>
        void Disable();
    }
}
