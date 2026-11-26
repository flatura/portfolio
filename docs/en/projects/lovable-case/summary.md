# Summary

"Watercolor on Pearl" is a jewelry workshop application originally built in Lovable. The first version included a storefront, piece management, Supabase authentication, and reservation requests.

I extended the application through a local AI-assisted SDLC on OpenCode. The work covered production and sales boards, piece classification and workflows, partial payments in several currencies, exchange rates, configurable settings, Russian localization, and piece video.

The updated application was checked, published back to Lovable, and supported after deployment so that implementation defects could be found.

**Stack:** React, TypeScript, TanStack Start, Supabase, PostgreSQL, OpenCode, and Lovable.


## Result of delivery
| Area | Before | After |
| --- | --- | --- |
| Piece management | Basic piece lifecycle | Filters, motifs, makers, and several workflows |
| Production and sales | Statuses on piece cards | Production and sales boards with a mobile layout |
| Payments | Basic sale scenario | Several payments, currencies, and outstanding balances |
| Rates | No built-in rate retrieval | Automatic rates, cache, and manual entry |
| Studio name | Hard-coded in HTML | Configured in settings |
| Piece media | Photographs | Photographs and video |