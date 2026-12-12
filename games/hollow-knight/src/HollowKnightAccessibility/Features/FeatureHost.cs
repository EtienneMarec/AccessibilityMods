using System;
using System.Collections.Generic;
using AccessibilityMods.HollowKnight.Core;

namespace AccessibilityMods.HollowKnight.Features
{
    /// <summary>
    /// Runs features and keeps the game safe: a feature that throws (for example
    /// because a game update removed its hook target) is logged and switched off
    /// for the rest of the session, never allowed to crash the game.
    /// </summary>
    public sealed class FeatureHost
    {
        private readonly List<IFeature> _features = new List<IFeature>();
        private readonly HashSet<string> _failed = new HashSet<string>();
        private readonly IModLog _log;

        public FeatureHost(IModLog log)
        {
            _log = log;
        }

        public void Add(IFeature feature)
        {
            _features.Add(feature);
        }

        public void ApplyAll(PlayerProfile profile)
        {
            foreach (IFeature feature in _features)
            {
                if (_failed.Contains(feature.Id))
                {
                    continue;
                }
                try
                {
                    feature.Apply(profile);
                }
                catch (Exception e)
                {
                    Fail(feature, e);
                }
            }
        }

        public void Fail(IFeature feature, Exception e)
        {
            _failed.Add(feature.Id);
            _log.Error(feature.Id + " failed and is disabled for this session: " + e);
            try
            {
                feature.Disable();
            }
            catch (Exception cleanup)
            {
                _log.Error(feature.Id + " could not be cleaned up: " + cleanup.Message);
            }
        }
    }
}
