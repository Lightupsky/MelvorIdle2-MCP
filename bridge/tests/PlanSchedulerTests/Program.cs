using System;
using System.Collections.Generic;
using Melvor2Bridge;

namespace PlanSchedulerTests
{
    internal static class Program
    {
        private static int _passed;
        private static int _failed;

        private static int Main()
        {
            Run("SameTick_ItemGainedMetWhenActionStopped_Advances", TestSameTickItemGainedMet);
            Run("SameTick_QuestStepDoneWhenActionStopped_Advances", TestSameTickQuestStepDone);
            Run("NextTick_ItemGainedMetOnNextTick_WaitsThenAdvances", TestNextTickItemGainedMet);
            Run("NextTick_QuestStepDoneOnNextTick_WaitsThenAdvances", TestNextTickQuestStepDone);
            Run("TrueShortage_ItemGainedNeverMet_PausesAfterConfirmTick", TestTrueShortagePauses);
            Run("TrueShortage_RetryPolicy_RetriesAfterConfirmTick", TestTrueShortageRetry);
            Run("TrueShortage_UntilExhaustedWithItemGained_AdvancesAsExhaustedAfterConfirmTick", TestTrueShortageUntilExhaustedWithCondition);
            Run("UntilExhaustedOnly_AdvancesImmediatelyWithoutConfirmDelay", TestUntilExhaustedOnlyImmediate);
            Run("TransientStop_ActionResumesOnNextTick_ResetsConfirmTicks", TestTransientStopResets);
            Run("ManualOverride_WhileRunning_Pauses", TestManualOverrideWhileRunning);

            Console.WriteLine($"Summary: {_passed} passed, {_failed} failed.");
            return _failed == 0 ? 0 : 1;
        }

        private static void Run(string name, Action test)
        {
            try
            {
                test();
                _passed++;
                Console.WriteLine($"[PASS] {name}");
            }
            catch (Exception ex)
            {
                _failed++;
                Console.WriteLine($"[FAIL] {name}: {ex.Message}");
            }
        }

        private static void AssertEqual<T>(T expected, T actual, string msg)
        {
            if (!EqualityComparer<T>.Default.Equals(expected, actual))
                throw new Exception($"{msg} (expected={expected}, actual={actual})");
        }

        private static void AssertContains(string haystack, string needle, string msg)
        {
            if (haystack == null || !haystack.Contains(needle, StringComparison.Ordinal))
                throw new Exception($"{msg} (expected '{haystack}' to contain '{needle}')");
        }

        private static PlanDefinition MakePlan() => new PlanDefinition
        {
            Name = "TestPlan",
            PauseOnManualOverride = true
        };

        private static PlanStep MakeClimbingBootsStep(string onUnexpectedStop = "pause", bool untilExhausted = false) => new PlanStep
        {
            Label = "Craft 3 ClimbingBoots",
            Op = "start_action",
            OnUnexpectedStop = onUnexpectedStop,
            Until = new StepUntil
            {
                ItemGained = new ItemGainedCondition
                {
                    Item = "MelvorBase:ClimbingBoots",
                    Amount = 3
                },
                UntilExhausted = untilExhausted
            }
        };

        private static PlanStep MakeMq3QuestStep() => new PlanStep
        {
            Label = "MQ3 Clear Rubble",
            Op = "start_action",
            OnUnexpectedStop = "pause",
            Until = new StepUntil
            {
                QuestStepDone = new QuestStepCondition
                {
                    Quest = "MelvorBase:MQ3",
                    Step = "0"
                }
            }
        };

        // Scenario 1a: 同轮达标 (item_gained)
        private static void TestSameTickItemGainedMet()
        {
            var plan = MakePlan();
            var step = MakeClimbingBootsStep();
            var startItems = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase)
            {
                ["MelvorBase:ClimbingBoots"] = 0
            };

            string met = PlanScheduler.EvaluateUntilConditionsCore(
                step, 10.0, 3, 0, 0, 0, startItems,
                item => item == "MelvorBase:ClimbingBoots" ? 3 : 0,
                _ => 1,
                (_, _) => (false, "n/a"),
                out string diag);

            AssertEqual("item_gained(MelvorBase:ClimbingBoots)>=3", met, "metReason");
            AssertContains(diag, "item_gained(MelvorBase:ClimbingBoots)=3/3(start=0,cur=3)", "diagnostics");

            int confirmTicks = 0;
            var decision = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.AdvanceConditionMet, decision.Action, "should advance immediately on same tick");
            AssertEqual("item_gained(MelvorBase:ClimbingBoots)>=3", decision.Reason, "advance reason");
            AssertEqual(0, confirmTicks, "confirmTicks stays 0");
        }

        // Scenario 1b: 同轮达标 (quest_step_done)
        private static void TestSameTickQuestStepDone()
        {
            var plan = MakePlan();
            var step = MakeMq3QuestStep();

            string met = PlanScheduler.EvaluateUntilConditionsCore(
                step, 5.0, 1, 0, 0, 0, new Dictionary<string, int>(),
                _ => 0, _ => 1,
                (q, s) => (true, "quest=InProgress,step[0]=Complete"),
                out string diag);

            AssertEqual("quest_done(MelvorBase:MQ3)", met, "metReason");
            AssertContains(diag, "quest=InProgress,step[0]=Complete", "diagnostics");

            int confirmTicks = 0;
            var decision = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Mining", "MelvorBase:Rubble",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.AdvanceConditionMet, decision.Action, "should advance on same-tick quest done");
            AssertEqual(0, confirmTicks, "confirmTicks stays 0");
        }

        // Scenario 2a: 下一轮才达标 (item_gained updates 1 tick after action stops)
        private static void TestNextTickItemGainedMet()
        {
            var plan = MakePlan();
            var step = MakeClimbingBootsStep();
            var startItems = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase)
            {
                ["MelvorBase:ClimbingBoots"] = 0
            };

            int confirmTicks = 0;

            // Tick 1: Action already stopped, bank still shows 2/3
            string met1 = PlanScheduler.EvaluateUntilConditionsCore(
                step, 9.0, 2, 0, 0, 0, startItems,
                item => item == "MelvorBase:ClimbingBoots" ? 2 : 0,
                _ => 1,
                (_, _) => (false, "n/a"),
                out string diag1);

            AssertEqual<string>(null, met1, "tick 1 metReason should be null");
            AssertContains(diag1, "item_gained(MelvorBase:ClimbingBoots)=2/3(start=0,cur=2)", "tick 1 diagnostics");

            var d1 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met1, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.WaitConfirmStopped, d1.Action, "tick 1 should wait 1 confirmation tick");
            AssertEqual(1, confirmTicks, "confirmTicks incremented to 1");

            // Tick 2: Bank now updated to 3/3 while action remains stopped
            string met2 = PlanScheduler.EvaluateUntilConditionsCore(
                step, 10.0, 3, 0, 0, 0, startItems,
                item => item == "MelvorBase:ClimbingBoots" ? 3 : 0,
                _ => 1,
                (_, _) => (false, "n/a"),
                out string diag2);

            AssertEqual("item_gained(MelvorBase:ClimbingBoots)>=3", met2, "tick 2 metReason");
            AssertContains(diag2, "item_gained(MelvorBase:ClimbingBoots)=3/3(start=0,cur=3)", "tick 2 diagnostics");

            var d2 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met2, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.AdvanceConditionMet, d2.Action, "tick 2 should advance once goal met");
            AssertEqual(0, confirmTicks, "confirmTicks reset to 0");
        }

        // Scenario 2b: 下一轮才达标 (quest_step_done updates 1 tick after action stops)
        private static void TestNextTickQuestStepDone()
        {
            var plan = MakePlan();
            var step = MakeMq3QuestStep();
            int confirmTicks = 0;

            // Tick 1: Action stopped, quest step still InProgress
            string met1 = PlanScheduler.EvaluateUntilConditionsCore(
                step, 4.0, 1, 0, 0, 0, new Dictionary<string, int>(),
                _ => 0, _ => 1,
                (q, s) => (false, "quest=InProgress,step[0]=InProgress"),
                out string diag1);

            AssertEqual<string>(null, met1, "tick 1 metReason");
            AssertContains(diag1, "step[0]=InProgress", "tick 1 quest diag");

            var d1 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Mining", "MelvorBase:Rubble",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met1, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.WaitConfirmStopped, d1.Action, "tick 1 waits");

            // Tick 2: Quest step now Complete
            string met2 = PlanScheduler.EvaluateUntilConditionsCore(
                step, 5.0, 1, 0, 0, 0, new Dictionary<string, int>(),
                _ => 0, _ => 1,
                (q, s) => (true, "quest=InProgress,step[0]=Complete"),
                out _);

            var d2 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Mining", "MelvorBase:Rubble",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met2, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.AdvanceConditionMet, d2.Action, "tick 2 advances");
            AssertEqual(0, confirmTicks, "confirmTicks reset");
        }

        // Scenario 3a: 真正缺料 (action stops and goal never met -> pauses on tick 2)
        private static void TestTrueShortagePauses()
        {
            var plan = MakePlan();
            var step = MakeClimbingBootsStep(onUnexpectedStop: "pause");
            var startItems = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase)
            {
                ["MelvorBase:ClimbingBoots"] = 0
            };
            int confirmTicks = 0;

            // Tick 1: Only 2 crafted, out of steel bars
            string met1 = PlanScheduler.EvaluateUntilConditionsCore(
                step, 9.0, 2, 0, 0, 0, startItems,
                item => item == "MelvorBase:ClimbingBoots" ? 2 : 0,
                _ => 1, (_, _) => (false, "n/a"), out _);

            var d1 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met1, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.WaitConfirmStopped, d1.Action, "tick 1 waits to confirm");
            AssertEqual(1, confirmTicks, "confirmTicks=1");

            // Tick 2: Still 2 crafted, still stopped -> must pause with action_stopped_unexpectedly
            string met2 = PlanScheduler.EvaluateUntilConditionsCore(
                step, 10.0, 2, 0, 0, 0, startItems,
                item => item == "MelvorBase:ClimbingBoots" ? 2 : 0,
                _ => 1, (_, _) => (false, "n/a"), out _);

            var d2 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: met2, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.PauseUnexpectedStop, d2.Action, "tick 2 pauses on true shortage");
            AssertEqual("action_stopped_unexpectedly", d2.Reason, "pause reason");
            AssertEqual(0, confirmTicks, "confirmTicks reset");
        }

        // Scenario 3b: 真正缺料 + on_unexpected_stop="retry"
        private static void TestTrueShortageRetry()
        {
            var plan = MakePlan();
            var step = MakeClimbingBootsStep(onUnexpectedStop: "retry");
            int confirmTicks = 0;

            var d1 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: null, ref confirmTicks, retryCount: 0);
            AssertEqual(RunningStepAction.WaitConfirmStopped, d1.Action, "tick 1 waits");

            var d2 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: null, ref confirmTicks, retryCount: 0);
            AssertEqual(RunningStepAction.RetryUnexpectedStop, d2.Action, "tick 2 retries");
        }

        // Scenario 3c: 真正缺料 + until_exhausted=true alongside item_gained
        private static void TestTrueShortageUntilExhaustedWithCondition()
        {
            var plan = MakePlan();
            var step = MakeClimbingBootsStep(onUnexpectedStop: "pause", untilExhausted: true);
            int confirmTicks = 0;

            var d1 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: null, ref confirmTicks, retryCount: 0);
            AssertEqual(RunningStepAction.WaitConfirmStopped, d1.Action, "tick 1 waits in case item_gained updates next tick");

            var d2 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: null, ref confirmTicks, retryCount: 0);
            AssertEqual(RunningStepAction.AdvanceExhausted, d2.Action, "tick 2 advances as action_exhausted");
            AssertEqual("action_exhausted", d2.Reason, "reason");
        }

        // Edge case: until_exhausted ONLY (no other conditions)
        private static void TestUntilExhaustedOnlyImmediate()
        {
            var plan = MakePlan();
            var step = new PlanStep
            {
                Label = "Smelt until out of ore",
                Op = "start_action",
                Until = new StepUntil { UntilExhausted = true }
            };
            int confirmTicks = 0;

            var d1 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Smithing", "MelvorBase:SteelBar",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: null, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.AdvanceExhausted, d1.Action, "until_exhausted only should advance immediately");
        }

        // Edge case: transient stop followed by running again
        private static void TestTransientStopResets()
        {
            var plan = MakePlan();
            var step = MakeClimbingBootsStep();
            int confirmTicks = 0;

            var d1 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: false, activeEntity: null, activeDescId: null,
                metReason: null, ref confirmTicks, retryCount: 0);
            AssertEqual(RunningStepAction.WaitConfirmStopped, d1.Action, "tick 1 waits");
            AssertEqual(1, confirmTicks, "confirmTicks=1");

            var d2 = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: true, activeEntity: "MelvorBase:Crafting", activeDescId: "MelvorBase:ClimbingBoots",
                metReason: null, ref confirmTicks, retryCount: 0);
            AssertEqual(RunningStepAction.Continue, d2.Action, "tick 2 continues");
            AssertEqual(0, confirmTicks, "confirmTicks reset to 0 when running");
        }

        // Edge case: manual override while running still pauses
        private static void TestManualOverrideWhileRunning()
        {
            var plan = MakePlan();
            var step = MakeClimbingBootsStep();
            int confirmTicks = 0;

            var d = PlanScheduler.DecideRunningStep(
                plan, step, "MelvorBase:Crafting", "MelvorBase:ClimbingBoots",
                isRunning: true, activeEntity: "MelvorBase:Woodcutting", activeDescId: "MelvorBase:NormalTree",
                metReason: null, ref confirmTicks, retryCount: 0);

            AssertEqual(RunningStepAction.PauseManualOverride, d.Action, "manual override pauses");
        }
    }
}
