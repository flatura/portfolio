# Context and Problem

The workshop already has a Lovable application: a storefront, product administration, photographs, a basic lifecycle, and reservation requests. The workshop name is hard-coded in the HTML.

The existing system does not cover the requested production, sales, and finance scenarios: different piece origins and workflows, other makers and motifs, a clear way to see production and sales, split payments, outstanding balances, currency conversion, and video.

The task is to extend the working application on its current stack, keep the established scenarios and data, and return the changes to Lovable.

The domain needs production stage, availability, publication, reservation, and payment to be represented separately. Financial history must keep the agreed amount, receipts, currency, and rate, and must not be recalculated from a piece edited later.

The workshop makes painted pieces, simpler handmade items, and ready-made pieces by other makers. These workflows need different production steps. Running every piece through the same sequence would invent work that never happened.

A partial payment creates a remaining balance, not a second sale. Rates and financial snapshots must stay explainable after a rate or a piece price changes. The system also separates public piece information from buyer contacts, private notes, and cost.
