# App Store Compliance Notes

## Core Guidelines
- **4.1 Design**: App provides unique value through offline AI chat
- **4.2 Safety**: No harmful content; all AI generated locally
- **4.3 In-App Purchase**: Free core features; optional premium models
- **4.4 Originality**: Based on open-source models, properly attributed

## Privacy & Data
- **5.1 Privacy**: No data collection; all processing on-device
- **Privacy Policy**: Clearly state "100% offline, no data sent to servers"
- **App Privacy Details**: Mark as "Does not collect data" in App Store Connect

## AI-Specific Considerations
- **AI Content**: Ensure generated content complies with community standards
- **Model Attribution**: Credit LLaMA, Phi-3, Mistral in app credits
- **No Cloud AI**: Explicitly avoid any server-side AI calls

## Technical Requirements
- **iOS 17+ Minimum**: Required for Core ML optimizations
- **Device Compatibility**: Supports A15+ for optimal performance
- **Binary Size**: Keep app <500MB to avoid cellular download limits
- **Performance**: Meet Apple's performance guidelines for AI apps

## Review Process Tips
- **Demo Video**: Show offline functionality, no network required
- **Test Account**: Provide test credentials if needed (none required)
- **Metadata**: App description emphasizes privacy and offline nature
- **Screenshots**: Highlight ChatGPT-like UI, dark mode, streaming

## Potential Rejection Risks
- **Misleading Claims**: Avoid "AI like ChatGPT" if too similar; focus on "offline assistant"
- **Content Generation**: Ensure no capability for harmful content generation
- **Third-Party Models**: Verify licenses allow commercial distribution

## Mitigation Strategies
- **Beta Testing**: Use TestFlight for internal validation
- **Legal Review**: Consult Apple guidelines and legal for AI apps
- **Transparency**: Open-source key components for trust
- **User Education**: In-app onboarding explains offline, private nature

## Post-Approval
- **Updates**: Clearly communicate new features in update notes
- **User Support**: Provide clear contact for issues
- **Analytics**: Optional, opt-in only, for crash reporting
